"""AI-6 eğitimi: 18 olay türünü ayıran kendi sınıflandırıcımız (softmax lojistik regresyon).

Akıştaki yeri:
  vektor_hazirla.py (PCA) -> [bu betik] -> veri/uretilen/siniflandirici.npz -> python_siniflandirici.py / simülatör

Çalıştırma (proje klasöründe, sistem açılmadan önce BİR KEZ):
  uv run python hazirlik/siniflandirici_egit.py

Ne yapar?
  1. Eğitim verisini hazırlar: 52 kütüphane örneği + test çağrılarının "egitim" bölümü.
     ("test" bölümü burada hiç açılmaz; ayar için "dogrulama" bölümü kullanılır.)
  2. Her olay türü için 128 sayılık bir ağırlık satırı öğrenir (gradyan inişi).
     Mantık: bir çağrıda doğru türün olasılığı düşükse, o türün satırı çağrıya biraz
     yaklaştırılır, yanlışlıkla yüksek çıkan türlerin satırı biraz uzaklaştırılır.
     Bu, bütün çağrılar üzerinde TUR_SAYISI kez tekrarlanır.
  3. Ağırlıkları 8-bit'e, sapmaları 32-bit tam sayıya çevirir (işlemci yalnızca tam sayı bilir).
  4. Olasılık tablosunun keskinliğini belirleyen "kaydirma" değerini seçer: doğrulama
     bölümünde puanın rengi (KIRMIZI / TURUNCU / SARI) beklenen renkle en çok uyuşan ve
     hiçbir KIRMIZI çağrıyı 45'in altına düşürmeyen değer.
  5. Modelin nasıl üretildiğini (ayarlar, ölçekler, kaydirma) model_bilgi.json'a yazar.
     Ölçüm SONUÇLARI bu dosyaya yazılmaz; onları tests/test_egitilmis_model.py kendisi hesaplar.
     Burada ekrana basılan ölçüm yalnızca bilgi içindir.
"""

import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.python_siniflandirici import BIR, Donusturucu, Model, siniflandir, us_tablosu_uret  # noqa: E402
from bom_calisma.tam_sayi_islemleri import nicemle  # noqa: E402

# ------------------------------------------------------------------ ayarlar
OGRENME_ORANI = 5.0   # 0,5 ile model yetersiz öğreniyordu (kayıp 0,81); 5 ile kayıp 0,36
TUR_SAYISI = 500
L2 = 0.001            # ağırlıkların aşırı büyümesini cezalandırır (az örnekli türlerde ezberi önler)
TOHUM = 112
KAYDIRMA_ADAYLARI = range(0, 20)
KRITIK_ESIK = 45      # KIRMIZI olması gereken çağrı bu puanın altına düşerse "kaçırıldı" sayılır

VERI = KOK / "veri"
URETILEN = VERI / "uretilen"


# ------------------------------------------------------------------ 1. veri
# NE İŞE YARAR: Eğitim (kütüphane + eğitim çağrıları) ve doğrulama verisini hazırlar; test bölümüne dokunmaz.
# KULLANAN: main.
def veri_hazirla(d: Donusturucu):
    siniflar = json.loads((VERI / "siniflar.json").read_text(encoding="utf-8"))["siniflar"]
    turler = [s["kod"] for s in siniflar]
    riskler = np.array([s["risk"] for s in siniflar], dtype=np.int64)
    indeks = {kod: i for i, kod in enumerate(turler)}

    kut = json.loads((VERI / "olay_kutuphanesi.json").read_text(encoding="utf-8"))["ornekler"]
    cag = json.loads((VERI / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
    ham = np.load(VERI / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
    ham_kut, ham_cag = ham[:len(kut)], ham[len(kut):]   # önbellekte ilk 52 satır kütüphane

    # Beklenen türü olmayan çağrılar (etiket: kutuphanede_yok) eğitime girmez.
    egt = [i for i, c in enumerate(cag) if c["bolum"] == "egitim" and c["beklenen"]["olay_turu"] in indeks]
    X = np.vstack([d.kucult(ham_kut), d.kucult(ham_cag[egt])])
    y = np.array([indeks[o["olay_turu"]] for o in kut] + [indeks[cag[i]["beklenen"]["olay_turu"]] for i in egt])

    dog = [i for i, c in enumerate(cag) if c["bolum"] == "dogrulama"]
    return turler, riskler, indeks, X, y, cag, dog, ham_cag


# ------------------------------------------------------------------ 2. eğitim
# NE İŞE YARAR: 18 skoru toplamı 1 olan olasılıklara çevirir (ondalıklı, yalnızca eğitimde).
# KULLANAN: egit.
def softmax(Z):
    Z = Z - Z.max(axis=1, keepdims=True)    # taşmayı önlemek için en büyüğü çıkar (sonuç değişmez)
    E = np.exp(Z)
    return E / E.sum(axis=1, keepdims=True)


# NE İŞE YARAR: ÖĞRENME: tahmin -> hata -> ağırlıkları düzelt; TUR_SAYISI kez tekrarlar.
# KULLANAN: main.
def egit(X, y, sinif_sayisi):
    """Tam küme gradyan inişi. Dengeli ağırlık: örneği az olan türün her örneği daha çok sayılır."""
    rng = np.random.default_rng(TOHUM)
    W = rng.normal(0, 0.01, size=(sinif_sayisi, X.shape[1]))
    b = np.zeros(sinif_sayisi)
    sayim = np.bincount(y, minlength=sinif_sayisi)
    ornek_agirligi = (len(y) / (sinif_sayisi * np.maximum(sayim, 1)))[y]
    ornek_agirligi = (ornek_agirligi / ornek_agirligi.sum())[:, None]
    Y = np.eye(sinif_sayisi)[y]                 # doğru tür 1, diğerleri 0

    for _ in range(TUR_SAYISI):
        P = softmax(X @ W.T + b)
        hata = (P - Y) * ornek_agirligi         # tahmin ile doğru cevap arasındaki fark
        W -= OGRENME_ORANI * (hata.T @ X + L2 * W)
        b -= OGRENME_ORANI * hata.sum(axis=0)
    kayip = float(-(ornek_agirligi[:, 0] * np.log(np.clip(P[np.arange(len(y)), y], 1e-12, 1))).sum())
    return W, b, kayip


# ------------------------------------------------------------------ 3. tam sayıya çevirme
# NE İŞE YARAR: Öğrenilen ondalıklı ağırlıkları 8-bit'e, sapmaları 32-bit tam sayıya çevirir.
# KULLANAN: main.
def tam_sayiya_cevir(W, b, vektor_olcegi):
    """Skor = W·x + b. x zaten (vektör ölçeği) ile çarpılmış 8-bit; W'yi de 8-bit'e çevirince
    çarpım (vektör ölçeği x ağırlık ölçeği) kadar büyür. Sapma da aynı ölçekle çarpılmalı."""
    agirlik_olcegi = 127.0 / float(np.abs(W).max())
    W8 = nicemle(W, agirlik_olcegi)
    sapma_olcegi = vektor_olcegi * agirlik_olcegi
    b32 = np.round(b * sapma_olcegi).astype(np.int32)
    return W8, b32, agirlik_olcegi, sapma_olcegi


# NE İŞE YARAR: Puanı renge çevirir: >= 75 KIRMIZI, >= 45 TURUNCU, değilse SARI.
# KULLANAN: kaydirma_sec, olc.
def renk(puan):
    return "KIRMIZI" if puan >= 75 else "TURUNCU" if puan >= 45 else "SARI"


# NE İŞE YARAR: Olasılık keskinliğini (kaydirma) puan renkleri en doğru çıkacak şekilde seçer.
# KULLANAN: main.
def kaydirma_sec(turler, riskler, W8, b32, X8, seviyeler):
    """kaydirma küçüldükçe olasılıklar keskinleşir (kazanan türün riski öne çıkar),
    büyüdükçe düzleşir (bütün türlerin ortalamasına yaklaşır). Doğrulama bölümünde puan
    renginin beklenen renkle en çok uyuştuğu ve KIRMIZI kaçırmayan değer seçilir."""
    tablo = us_tablosu_uret()
    en_iyi = (None, -1.0)
    for k in KAYDIRMA_ADAYLARI:
        m = Model(turler, riskler, W8, b32, k, tablo, "AI-6")
        puanlar = [siniflandir(m, x)["anlam_puani"] for x in X8]
        kacan = sum(p < KRITIK_ESIK for p, s in zip(puanlar, seviyeler) if s == "KIRMIZI")
        uyum = float(np.mean([renk(p) == s for p, s in zip(puanlar, seviyeler)]))
        if kacan == 0 and uyum > en_iyi[1]:
            en_iyi = (k, uyum)
    return en_iyi


# ------------------------------------------------------------------ 4. ölçüm
# NE İŞE YARAR: Doğrulama sonuçlarını hesaplar; yalnızca ekrana bilgi olarak basılır, dosyaya yazılmaz.
# KULLANAN: main.
def olc(model, d, cag, dog, ham_cag, indeks, W, b):
    X8 = d.vektore_cevir(ham_cag[dog])
    Xf = d.kucult(ham_cag[dog])
    sonuc = [siniflandir(model, x) for x in X8]
    tahmin_float = np.argmax(Xf @ W.T + b, axis=1)

    etiketli = [j for j, i in enumerate(dog) if cag[i]["beklenen"]["olay_turu"] in indeks]
    dogru = [sonuc[j]["olay_turu"] == cag[dog[j]]["beklenen"]["olay_turu"] for j in etiketli]
    uyum = [indeks[sonuc[j]["olay_turu"]] == tahmin_float[j] for j in range(len(dog))]

    renk_uyumu = np.mean([renk(s["anlam_puani"]) == cag[i]["beklenen"]["seviye"] for s, i in zip(sonuc, dog)])
    kirmizi = [j for j, i in enumerate(dog) if cag[i]["beklenen"]["seviye"] == "KIRMIZI"]
    kacan = [{"id": cag[dog[j]]["id"], "beklenen": cag[dog[j]]["beklenen"]["olay_turu"],
              "bulunan": sonuc[j]["olay_turu"], "puan": sonuc[j]["anlam_puani"]}
             for j in kirmizi if sonuc[j]["anlam_puani"] < KRITIK_ESIK]

    tur = {}
    for j in etiketli:
        t = cag[dog[j]]["beklenen"]["olay_turu"]
        tur.setdefault(t, [0, 0])
        tur[t][0] += 1
        tur[t][1] += sonuc[j]["olay_turu"] == t
    return {
        "cagri_sayisi": len(etiketli),
        "dogruluk": round(float(np.mean(dogru)), 4),
        "float_tam_sayi_uyumu": round(float(np.mean(uyum)), 4),
        "renk_uyumu": round(float(renk_uyumu), 4),
        "kirmizi_sayisi": len(kirmizi),
        "kacirilan_kirmizi": kacan,
        "ortalama_guven": round(float(np.mean([s["guven"] for s in sonuc])) / BIR, 3),
        "tur_bazinda": {t: f"{v[1]}/{v[0]}" for t, v in tur.items()},
    }


# NE İŞE YARAR: Hepsini sırayla çalıştırır; siniflandirici.npz ve model_bilgi.json dosyalarını yazar.
# KULLANAN: komut satırı (uv run python hazirlik/siniflandirici_egit.py).
def main():
    d = Donusturucu.yukle()
    turler, riskler, indeks, X, y, cag, dog, ham_cag = veri_hazirla(d)
    print(f"[1] Eğitim verisi: {len(y)} vektör")

    W, b, kayip = egit(X, y, len(turler))
    print(f"[2] Eğitim bitti ({TUR_SAYISI} tur, kayıp {kayip:.3f})")

    W8, b32, ao, so = tam_sayiya_cevir(W, b, d.olcek)
    seviyeler = [cag[i]["beklenen"]["seviye"] for i in dog]
    kaydirma, renk_uyumu = kaydirma_sec(turler, riskler, W8, b32, d.vektore_cevir(ham_cag[dog]), seviyeler)
    print(f"[3] Tam sayıya çevrildi: ağırlık ölçeği {ao:.1f}, kaydirma {kaydirma} (renk uyumu %{100 * renk_uyumu:.1f})")

    model = Model(turler, riskler, W8, b32, kaydirma, us_tablosu_uret(), "AI-6")
    model.kaydet(URETILEN / "siniflandirici.npz")

    o = olc(model, d, cag, dog, ham_cag, indeks, W, b)
    bilgi = {
        "kaynak": "AI-6", "tarih": datetime.now().isoformat(timespec="seconds"),
        "ayarlar": {"ogrenme_orani": OGRENME_ORANI, "tur_sayisi": TUR_SAYISI, "l2": L2, "tohum": TOHUM,
                    "sinif_agirligi": "dengeli"},
        "olcek": {"vektor": d.olcek, "agirlik": ao, "sapma": so}, "kaydirma": kaydirma,
        "puan_formulu": "beklenen risk: Σ(e[k]·risk[k]) / Σe[k]",
    }
    (URETILEN / "model_bilgi.json").write_text(json.dumps(bilgi, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[4] Doğrulama ({o['cagri_sayisi']} çağrı): doğruluk %{100 * o['dogruluk']:.1f}, "
          f"ondalıklı modelle uyum %{100 * o['float_tam_sayi_uyumu']:.1f}, renk uyumu %{100 * o['renk_uyumu']:.1f}")
    print(f"    Kaçırılan KIRMIZI: {len(o['kacirilan_kirmizi'])} / {o['kirmizi_sayisi']}")
    print("    Tür bazında:", ", ".join(f"{t} {v}" for t, v in o["tur_bazinda"].items()))


if __name__ == "__main__":
    main()
