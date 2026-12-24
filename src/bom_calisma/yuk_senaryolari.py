"""Senaryolar (Adım 11): normal gün (1.000 çağrı) ve afet (10.000 çağrı).

Çalıştırma (proje klasöründe):  uv run python -m bom_calisma.yuk_senaryolari

Çağrılar yalnızca DOĞRULAMA bölümünden (200 çağrı) sabit tohumla, yerine koyarak çekilir:
  normal  1.000 çağrı, doğrulama bölümünün kendi dağılımı (KIRMIZI ≈ %53)
  afet   10.000 çağrı, KIRMIZI çağrılar 4 kat ağırlıklı (KIRMIZI ≈ %82)

Kısayol (yaklaşım DEĞİL): Simülatör deterministik; aynı vektör her seferinde aynı skorları ve aynı
çevrimi verir. Bu yüzden 200 farklı çağrının her biri her mimaride BİR KEZ simüle edilir (Python ile
birebir denetlenir), senaryo toplamları bu sonuçlardan hesaplanır. 10.000 çağrıyı tek tek simüle etmek
aynı sayıları verirdi.

Ölçülenler: toplam ve çağrı başına çevrim (ort / en az / en çok), tür doğruluğu, renk uyumu,
kaçan KIRMIZI. Çevrim saniyeye çevrilmez (karar 19 Ara).
Çıktı: ekrana tablo + sonuclar/senaryolar.json
"""

import json
import random
import time

import numpy as np

from .program_karsilastirma import Kosucu
from .python_siniflandirici import Donusturucu, Model, siniflandir
from .simulator.siniflandirma import KOK

SONUC_DOSYA = KOK / "sonuclar" / "senaryolar.json"
MIMARILER = ["risc", "hibrit", "hibrit_acik", "cisc"]
SENARYOLAR = [("normal", 1_000, 1), ("afet", 10_000, 4)]      # (ad, çağrı sayısı, KIRMIZI ağırlığı)
TOHUM = 112


def seviye(risk: int) -> str:
    return "KIRMIZI" if risk >= 75 else "TURUNCU" if risk >= 45 else "SARI"


# NE İŞE YARAR: Doğrulama çağrılarını beklenen etiketleri ve int8 vektörleriyle birlikte okur.
def dogrulama_cagrilari() -> list:
    cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
    ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
    d = Donusturucu.yukle()
    return [{"id": c["id"], "beklenen": c["beklenen"], "x8": d.vektore_cevir(ham[52 + j])}
            for j, c in enumerate(cag) if c["bolum"] == "dogrulama"]


def main() -> None:
    bas = time.time()
    model = Model.yukle()
    k = Kosucu(model)
    cagrilar = dogrulama_cagrilari()
    print(f"Senaryolar · {len(cagrilar)} farklı doğrulama çağrısı × {len(MIMARILER)} mimari simüle ediliyor…")

    # ---------------- her çağrı, her mimaride bir kez (Python ile birebir denetim)
    sonuc = {}                                  # (mimari, id) → {cevrim, kazanan, puan}
    for c in cagrilar:
        p = siniflandir(model, c["x8"])
        for m in MIMARILER:
            r = k.calistir(m, c["x8"], yonlendirme=True, tahmin="2bit")
            if (r["skorlar"] != list(p["skorlar"]) or model.turler[r["kazanan"]] != p["olay_turu"]
                    or r["puan"] != p["anlam_puani"]):
                raise AssertionError(f"{m}: {c['id']} Python'dan farklı")
            sonuc[(m, c["id"])] = r
    print(f"  {len(sonuc)} çalıştırma, hepsi Python ile birebir ({time.time() - bas:.0f} sn)\n")

    RISCE = "RISC'e göre"
    rapor = {"aciklama": "Adım 11 senaryoları. Çağrılar doğrulama bölümünden, yerine koyarak, tohum 112.",
             "senaryolar": {}}
    for ad, n, kirmizi_agirlik in SENARYOLAR:
        rng = random.Random(TOHUM)
        agirlik = [kirmizi_agirlik if c["beklenen"]["seviye"] == "KIRMIZI" else 1 for c in cagrilar]
        secilen = rng.choices(cagrilar, weights=agirlik, k=n)

        # doğruluk (mimariden bağımsız: dört mimari de aynı türü ve puanı veriyor, yukarıda denetlendi)
        ilk = MIMARILER[0]
        tur_say = tur_dogru = renk_uyum = kirmizi = kacan = 0
        for c in secilen:
            r, b = sonuc[(ilk, c["id"])], c["beklenen"]
            if b["olay_turu"] is not None:
                tur_say += 1
                tur_dogru += model.turler[r["kazanan"]] == b["olay_turu"]
            renk_uyum += seviye(r["puan"]) == b["seviye"]
            if b["seviye"] == "KIRMIZI":
                kirmizi += 1
                kacan += seviye(r["puan"]) != "KIRMIZI"

        print(f"━━ {ad.upper()} · {n:,} çağrı · KIRMIZI %{100 * kirmizi / n:.0f}")
        print(f"   tür doğru %{100 * tur_dogru / tur_say:.1f} ({tur_say:,} etiketli çağrıda) · "
              f"renk uyumu %{100 * renk_uyum / n:.1f} · kaçan KIRMIZI {kacan} / {kirmizi:,}")
        print(f"   {'mimari':<13}{'toplam çevrim':>16}{'çağrı başına':>14}{'en az':>9}{'en çok':>9}{RISCE:>13}")
        mim = {}
        for m in MIMARILER:
            cv = [sonuc[(m, c["id"])]["cevrim"] for c in secilen]
            mim[m] = {"toplam_cevrim": sum(cv), "ortalama": sum(cv) / n, "en_az": min(cv), "en_cok": max(cv)}
        for m in MIMARILER:
            o = mim[m]
            print(f"   {m:<13}{o['toplam_cevrim']:>16,}{o['ortalama']:>14,.0f}{o['en_az']:>9,}{o['en_cok']:>9,}"
                  f"{'×' + format(mim['risc']['toplam_cevrim'] / o['toplam_cevrim'], '.2f'):>13}")
        print()
        rapor["senaryolar"][ad] = {
            "cagri": n, "kirmizi_agirligi": kirmizi_agirlik, "kirmizi_orani": kirmizi / n,
            "tur_dogrulugu": tur_dogru / tur_say, "renk_uyumu": renk_uyum / n,
            "kirmizi": kirmizi, "kacan_kirmizi": kacan, "mimari": mim}

    SONUC_DOSYA.parent.mkdir(exist_ok=True)
    SONUC_DOSYA.write_text(json.dumps(rapor, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"kaydedildi: {SONUC_DOSYA.relative_to(KOK)} · {time.time() - bas:.0f} sn")


if __name__ == "__main__":
    main()
