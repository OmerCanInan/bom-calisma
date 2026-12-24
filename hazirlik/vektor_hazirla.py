"""Vektör hazırlığı: sistem açılmadan önce BİR KEZ çalıştırılır.

Çalıştırma (proje klasöründe):  uv run hazirlik/vektor_hazirla.py

Adımlar:
  1. bge-m3 ile kütüphanedeki 52 örneği ve 1000 test çağrısını 1024 boyutlu vektöre çevirir.
     Sonuç önbelleğe yazılır (veri/onbellek/). Metinler ve model değişmedikçe
     bir sonraki çalıştırmada bge-m3 hiç açılmaz.
  2. PCA'yı kütüphane + `egitim` bölümündeki çağrılarla eğitir (1024 -> EMBEDDING_BOYUT).
  3. Kütüphane vektörlerini PCA'dan geçirir, boyca eşitler (normalize), 8-bit'e çevirir.
  4. Çıktıları veri/uretilen/ klasörüne yazar.
  5. Doğrulama bölümünde ölçüm yapar: 1024 / 64 / 128 / 256 boyutta ve 8-bit'te
     "en yakın örnek doğru olay türünü buldu mu?" oranı. (Test bölümüne dokunmaz.)

Çıktılar:
  veri/uretilen/pca.npz                    PCA'nın ortalaması ve yönleri
  veri/uretilen/kutuphane_vektorleri.bin   52 x BOYUT, int8, satır satır art arda (simülatör belleği)
  veri/uretilen/kutuphane_etiketleri.json  satır no -> örnek id ve olay türü
  veri/uretilen/vektor_bilgi.json          boyut, ölçek, parmak izi, ölçüm sonuçları
  veri/onbellek/ham_vektorler.npz          ham 1024 boyutlu vektörler (gitignore'da)
"""

import hashlib
import json
import os
import sys
import time
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------- ayarlar
# NE İŞE YARAR: .env dosyasındaki ayarları (model adı, vektör boyutu) okur.
# KULLANAN: main.
def env_oku():
    """.env dosyasını okur (ek paket gerekmesin diye elle). Var olan ortam değişkenlerini ezmez."""
    for ad in (".env", ".env.example"):
        yol = KOK / ad
        if not yol.exists():
            continue
        for satir in yol.read_text(encoding="utf-8").splitlines():
            satir = satir.strip()
            if not satir or satir.startswith("#") or "=" not in satir:
                continue
            anahtar, deger = satir.split("=", 1)
            os.environ.setdefault(anahtar.strip(), deger.strip())


env_oku()  # HF_HUB_OFFLINE, model yüklenmeden önce ayarlanmalı

import numpy as np  # noqa: E402

MODEL = os.environ.get("EMBEDDING_MODEL", "BAAI/bge-m3")
BOYUT = int(os.environ.get("EMBEDDING_BOYUT", "128"))
KUTUPHANE = KOK / os.environ.get("OLAY_KUTUPHANESI", "veri/olay_kutuphanesi.json")
CAGRILAR = KOK / os.environ.get("TEST_CAGRILARI", "veri/test_cagrilari.json")
URETILEN = KOK / "veri" / "uretilen"
ONBELLEK = KOK / "veri" / "onbellek"
ONBELLEK_DOSYA = ONBELLEK / "ham_vektorler.npz"


# ---------------------------------------------------------------- 1. ham vektörler (önbellekli)
# NE İŞE YARAR: Bütün metinlerden kısa bir özet çıkarır; metin değişirse önbelleğin eskidiği anlaşılır.
# KULLANAN: ham_vektorler.
def parmak_izi(metinler):
    """Model adı + bütün metinlerden kısa bir özet. Biri değişirse özet de değişir."""
    h = hashlib.sha256(MODEL.encode("utf-8"))
    for m in metinler:
        h.update(b"\x00" + m.encode("utf-8"))
    return h.hexdigest()[:16]


# NE İŞE YARAR: Metinleri bge-m3 ile 1024 sayılık vektörlere çevirir; sonucu önbelleğe yazar/okur.
# KULLANAN: main.  İLERİDE: canlı çağrılar için bge-m3'ü servis çalıştıracak (Adım 3).
def ham_vektorler(metinler):
    iz = parmak_izi(metinler)
    if ONBELLEK_DOSYA.exists():
        d = np.load(ONBELLEK_DOSYA)
        if str(d["parmak_izi"]) == iz:
            print(f"[1] Önbellek geçerli ({iz}), bge-m3 açılmadı.")
            return d["vektorler"].astype(np.float32), iz
        print("[1] Önbellek eski (metin ya da model değişmiş), yeniden hesaplanıyor.")

    from sentence_transformers import SentenceTransformer
    import torch

    cihaz = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[1] bge-m3 yükleniyor... (cihaz: {cihaz})")
    t0 = time.time()
    model = SentenceTransformer(MODEL, device=cihaz)
    print(f"    yüklendi: {time.time() - t0:.1f} sn")
    t0 = time.time()
    v = model.encode(metinler, batch_size=16, normalize_embeddings=True,
                     show_progress_bar=True, convert_to_numpy=True)
    sure = time.time() - t0
    print(f"    {len(metinler)} metin: {sure:.1f} sn (metin başına {1000 * sure / len(metinler):.0f} ms)")
    ONBELLEK.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(ONBELLEK_DOSYA, vektorler=v.astype(np.float16), parmak_izi=iz)
    return v.astype(np.float32), iz


# ---------------------------------------------------------------- 2. PCA
# NE İŞE YARAR: 1024 sayının içinden en çok bilgi taşıyan k yönü bulur (PCA öğrenme).
# KULLANAN: main.
def pca_egit(X, k):
    """X: (n, 1024). Ortalamayı çıkarır, en çok değişen k yönü bulur (SVD ile)."""
    ort = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - ort, full_matrices=False)
    varyans = s ** 2
    korunan = float(varyans[:k].sum() / varyans.sum())
    return ort, Vt[:k], korunan


# NE İŞE YARAR: Vektörleri k boyuta indirir ve uzunluğunu 1 yapar (python_siniflandirici.Donusturucu.kucult ile aynı).
# KULLANAN: main.
def indir(X, ort, yonler):
    """1024 -> k, sonra boyca eşitle (her vektörün uzunluğu 1)."""
    Y = (X - ort) @ yonler.T
    return Y / np.linalg.norm(Y, axis=1, keepdims=True)


# ---------------------------------------------------------------- 3. 8-bit
# NE İŞE YARAR: En büyük değer 127'ye denk gelecek şekilde 8-bit ölçeğini bulur (217,5).
# KULLANAN: main.
def olcek_bul(K):
    """Kütüphanedeki en büyük mutlak değer 127'ye denk gelecek şekilde tek bir ölçek."""
    return 127.0 / float(np.abs(K).max())


# NE İŞE YARAR: Ölçekle çarpar, yuvarlar, -127..127'ye kırpar (sayilar.nicemle ile aynı).
# KULLANAN: main.
def sekiz_bit(Y, olcek):
    return np.clip(np.round(Y * olcek), -127, 127).astype(np.int8)


# ---------------------------------------------------------------- 5. ölçüm
# NE İŞE YARAR: 'En yakın örnek doğru türü buldu mu?' oranını ölçer (boyut karşılaştırması).
# KULLANAN: main.
def dogruluk(Q, K, q_tur, k_tur):
    """Her çağrı için en benzer kütüphane örneğini bul; türü doğru mu?"""
    benzerlik = Q.astype(np.int64 if Q.dtype == np.int8 else np.float32) @ \
        K.astype(np.int64 if K.dtype == np.int8 else np.float32).T
    en_yakin = benzerlik.argmax(axis=1)
    return float(np.mean([k_tur[j] == t for j, t in zip(en_yakin, q_tur)]))


# ---------------------------------------------------------------- ana akış
# NE İŞE YARAR: Hepsini sırayla çalıştırır; pca.npz, vektor_bilgi.json ve kütüphane dosyalarını yazar.
# KULLANAN: komut satırı (uv run hazirlik/vektor_hazirla.py).
def main():
    kut = json.loads(KUTUPHANE.read_text(encoding="utf-8"))["ornekler"]
    cag = json.loads(CAGRILAR.read_text(encoding="utf-8"))["cagrilar"]
    if any("bolum" not in c for c in cag):
        sys.exit("HATA: test çağrılarında 'bolum' alanı yok (sürüm 3 gerekli).")

    metinler = [o["metin"] for o in kut] + [c["metin"] for c in cag]
    X, iz = ham_vektorler(metinler)
    XK, XC = X[:len(kut)], X[len(kut):]

    egitim = np.array([c["bolum"] == "egitim" for c in cag])
    # Doğrulamada sadece kütüphanede karşılığı olan türler ölçülür (acil_degil dahil).
    kut_turleri = {o["olay_turu"] for o in kut}
    dog = [i for i, c in enumerate(cag)
           if c["bolum"] == "dogrulama" and c["beklenen"]["olay_turu"] in kut_turleri]
    k_tur = [o["olay_turu"] for o in kut]
    q_tur = [cag[i]["beklenen"]["olay_turu"] for i in dog]

    PCA_X = np.vstack([XK, XC[egitim]])
    print(f"[2] PCA eğitimi: {len(PCA_X)} metin (52 kütüphane + {egitim.sum()} eğitim çağrısı)")

    # Ölçüm: farklı boyutlar
    olcum = {"1024_float": round(dogruluk(XC[dog], XK, q_tur, k_tur), 4)}
    for k in sorted({64, 128, 256, BOYUT}):
        ort, yon, korunan = pca_egit(PCA_X, k)
        K, Q = indir(XK, ort, yon), indir(XC[dog], ort, yon)
        o = olcek_bul(K)
        olcum[f"{k}_float"] = round(dogruluk(Q, K, q_tur, k_tur), 4)
        olcum[f"{k}_8bit"] = round(dogruluk(sekiz_bit(Q, o), sekiz_bit(K, o), q_tur, k_tur), 4)
        olcum[f"{k}_korunan_bilgi"] = round(korunan, 4)

    # Asıl çıktı: seçilen BOYUT
    ort, yon, korunan = pca_egit(PCA_X, BOYUT)
    K = indir(XK, ort, yon)
    olcek = olcek_bul(K)
    K8 = sekiz_bit(K, olcek)

    URETILEN.mkdir(parents=True, exist_ok=True)
    np.savez(URETILEN / "pca.npz", ortalama=ort.astype(np.float32), yonler=yon.astype(np.float32))
    (URETILEN / "kutuphane_vektorleri.bin").write_bytes(K8.tobytes(order="C"))
    (URETILEN / "kutuphane_etiketleri.json").write_text(json.dumps(
        [{"satir": i, "id": o["id"], "olay_turu": o["olay_turu"]} for i, o in enumerate(kut)],
        ensure_ascii=False, indent=2), encoding="utf-8")
    bilgi = {
        "model": MODEL, "boyut": BOYUT, "satir": len(kut), "bicim": "int8, satır satır (row-major)",
        "olcek": olcek, "aciklama_olcek": "8-bit değer = yuvarla(normalize vektör x olcek); "
                                          "gelen çağrı da aynı ölçekle çevrilir",
        "pca_egitim_metni": int(len(PCA_X)), "korunan_bilgi": round(korunan, 4),
        "parmak_izi": iz, "dogrulama_olcumu": olcum, "dogrulama_cagri_sayisi": len(dog),
    }
    (URETILEN / "vektor_bilgi.json").write_text(json.dumps(bilgi, ensure_ascii=False, indent=2),
                                                encoding="utf-8")

    print(f"[3] {BOYUT} boyut, korunan bilgi %{100 * korunan:.1f}, ölçek {olcek:.1f}")
    print(f"[4] Yazıldı: {URETILEN.relative_to(KOK)}/ "
          f"(kutuphane_vektorleri.bin = {K8.nbytes} bayt)")
    print(f"[5] Doğrulama ({len(dog)} çağrı) - en yakın örnek doğru türü buldu mu:")
    for ad, deger in olcum.items():
        if "korunan" in ad:
            continue
        print(f"      {ad:12} %{100 * deger:.1f}")


if __name__ == "__main__":
    main()
