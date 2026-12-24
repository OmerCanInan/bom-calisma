"""Python sınıflandırıcı: BOM'un işini işlemcinin yapacağı gibi, yalnızca TAM SAYILARLA yapar.

Akıştaki yeri:
  metin -> bge-m3 (1024 float) -> [vektore_cevir] PCA 128 -> 8-bit -> [siniflandir] 18 skor -> tür + puan

Ne işe yarar?
  1) Simülatör yazıldığında aynı girdiyle aynı sonucu vermeli (test T4). Ölçü bu dosyadır.
  2) 1000 / 10 bin çağrılık testlerde hızlı yol (simülatör yavaş).
  3) Canlı sistemde simülatör hata verirse yedek (sözleşmede hesaplayan: "python").

Model dosyası (veri/uretilen/siniflandirici.npz) içindekiler:
  agirlik     18 x 128 int8   her olay türü için bir satır (sıra: veri/siniflar.json)
  sapma       18 int32        her türün başlangıç skoru
  kaynak      metin           modeli kimin ürettiği
  egitim      metin (JSON)    eğitim tarihi, çağrı kümesinin sürümü, eğitim ayarları
"""

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .tam_sayi_islemleri import carp_topla_hizli, nicemle

KOK = Path(__file__).resolve().parents[2]
URETILEN = KOK / "veri" / "uretilen"
MODEL_DOSYA = URETILEN / "siniflandirici.npz"
HAM_BOYUT, BOYUT = 1024, 128      # bge-m3'ün çıktısı, işlemciye giden vektör


# ------------------------------------------------------------------ 1. vektör hazırlığı
# NE İŞE YARAR: bge-m3'ün 1024 sayılık çıktısını işlemcinin anlayacağı 128 sayılık 8-bit vektöre çevirir.
# KULLANAN: siniflandirici_egit, test_python_hesabi, test_egitilmis_model.  İLERİDE: servis (Adım 3).
@dataclass
class Donusturucu:
    """bge-m3'ün 1024 boyutlu çıktısını 128 boyutlu 8-bit vektöre çevirir."""
    ortalama: np.ndarray  # (1024,)
    yonler: np.ndarray    # (128, 1024)
    olcek: float

    # NE İŞE YARAR: PCA yönlerini ve ölçeği dosyadan (pca.npz, vektor_bilgi.json) okur.
    # KULLANAN: siniflandirici_egit, testler.  İLERİDE: servis açılışı (Adım 3).
    @classmethod
    def yukle(cls) -> "Donusturucu":
        pca = np.load(URETILEN / "pca.npz")
        bilgi = json.loads((URETILEN / "vektor_bilgi.json").read_text(encoding="utf-8"))
        return cls(pca["ortalama"], pca["yonler"], float(bilgi["olcek"]))

    # NE İŞE YARAR: Boyutlar yanlışsa nedenini söyleyen bir hata verir.
    # KULLANAN: servis açılışı.
    def denetle(self) -> None:
        if self.ortalama.shape != (HAM_BOYUT,):
            raise ValueError(f"ortalama {self.ortalama.shape}, beklenen ({HAM_BOYUT},)")
        if self.yonler.shape != (BOYUT, HAM_BOYUT):
            raise ValueError(f"yonler {self.yonler.shape}, beklenen ({BOYUT}, {HAM_BOYUT})")
        if not self.olcek > 0:
            raise ValueError(f"olcek {self.olcek}, sıfırdan büyük olmalı")

    # NE İŞE YARAR: 1024 -> 128 (PCA) ve uzunluğu 1 yapma; sonuç hâlâ ondalıklı.
    # KULLANAN: siniflandirici_egit (eğitim ondalıklı vektörle yapılır), vektore_cevir.
    def kucult(self, ham: np.ndarray) -> np.ndarray:
        """ham: (n, 1024) float -> (n, 128) float, uzunluğu 1.

        İki adım (hazirlik/vektor_hazirla.py ile birebir aynı olmak zorunda):
          a) ortalamayı çıkar, 128 yöne izdüşür   (PCA)
          b) uzunluğu 1 yap                         (normalize)
        Eğitim bu ondalıklı hâli kullanır; işlemciye 8-bit hâli gider (vektore_cevir).
        """
        X = np.atleast_2d(ham).astype(np.float32)
        Y = (X - self.ortalama) @ self.yonler.T
        return Y / np.linalg.norm(Y, axis=1, keepdims=True)

    # NE İŞE YARAR: kucult + 8-bit'e çevirme; işlemciye giden vektörü üretir.
    # KULLANAN: siniflandirici_egit, testler.  İLERİDE: servis, her çağrıda (Adım 3).
    def vektore_cevir(self, ham: np.ndarray) -> np.ndarray:
        """ham: (1024,) ya da (n, 1024) float -> aynı biçimde (128,) / (n, 128) int8.

        kucult + c) ölçekle çarp, yuvarla, kırp (8-bit).
        """
        Q = nicemle(self.kucult(ham), self.olcek)
        return Q[0] if ham.ndim == 1 else Q


# ------------------------------------------------------------------ 2. model
# NE İŞE YARAR: Sınıflandırıcının bütün parçalarını (ağırlık, sapma, türler, riskler) bir arada tutar.
# KULLANAN: siniflandirici_egit, siniflandir, testler.  İLERİDE: servis, simülatör (Adım 3, 7).
@dataclass
class Model:
    turler: list           # 18 kod, siniflar.json sırasıyla
    riskler: np.ndarray    # (18,) 0..100
    agirlik: np.ndarray    # (18, 128) int8
    sapma: np.ndarray      # (18,) int32
    kaynak: str = ""        # "merkez (geçici)" ya da "AI-6"
    egitim: dict = field(default_factory=dict)   # tarih, cagri_surumu, ayarlar

    # NE İŞE YARAR: Modeli veri/uretilen/siniflandirici.npz dosyasına yazar.
    # KULLANAN: siniflandirici_egit.
    def kaydet(self, dosya: Path = MODEL_DOSYA) -> None:
        np.savez(dosya, agirlik=self.agirlik, sapma=self.sapma, kaynak=self.kaynak,
                 egitim=json.dumps(self.egitim, ensure_ascii=False))

    # NE İŞE YARAR: Modeli siniflandirici.npz'den okur; türleri ve riskleri siniflar.json'dan alır.
    # KULLANAN: test_egitilmis_model.  İLERİDE: servis açılışı (Adım 3).
    @classmethod
    def yukle(cls, dosya: Path = MODEL_DOSYA) -> "Model":
        d = np.load(dosya)
        turler, riskler = _siniflar()
        return cls(turler, riskler, d["agirlik"], d["sapma"], str(d["kaynak"]), json.loads(str(d["egitim"])))


    # NE İŞE YARAR: Dizilerin boyutu, türü ya da değerleri yanlışsa nedenini söyleyen bir hata verir.
    # KULLANAN: servis açılışı.
    def denetle(self) -> None:
        n = len(self.turler)
        for ad, dizi, boyut, tur in (("agirlik", self.agirlik, (n, BOYUT), np.int8),
                                     ("sapma", self.sapma, (n,), np.int32)):
            if dizi.shape != boyut or dizi.dtype != tur:
                raise ValueError(f"{ad} {dizi.shape} {dizi.dtype}, beklenen {boyut} {np.dtype(tur)}")
        if self.riskler.shape != (n,) or self.riskler.min() < 0 or self.riskler.max() > 100:
            raise ValueError(f"risk puanları {n} tane ve 0-100 arasında olmalı")
        en_buyuk = 127 * np.abs(self.agirlik.astype(np.int64)).sum(axis=1) + np.abs(self.sapma.astype(np.int64))
        if en_buyuk.max() >= 2 ** 31:
            raise ValueError("sapma çok büyük: skor 32 bite sığmayabilir")


# NE İŞE YARAR: siniflar.json'dan 18 türün sabit sırasını ve risklerini okur.
# KULLANAN: Model.yukle, merkez_modeli.
def _siniflar():
    s = json.loads((KOK / "veri" / "siniflar.json").read_text(encoding="utf-8"))["siniflar"]
    return [x["kod"] for x in s], np.array([x["risk"] for x in s], dtype=np.int64)


# NE İŞE YARAR: GEÇİCİ model: her türün ağırlığı o türün kütüphane örneklerinin ortalaması (eğitimsiz).
# KULLANAN: yalnızca test_python_hesabi.  Asıl model AI-6'dır (siniflandirici_egit).
def merkez_modeli() -> Model:
    """GEÇİCİ model: AI-6 eğitilene kadar (Adım 2) kullanılır.

    Her olay türünün ağırlık satırı = kütüphanedeki o türe ait örneklerin ortalaması.
    Çağrı, "ortalamasına en çok benzediği" türe atanır. Eğitim yok, sadece ortalama.
    """
    turler, riskler = _siniflar()
    bilgi = json.loads((URETILEN / "vektor_bilgi.json").read_text(encoding="utf-8"))
    K = np.fromfile(URETILEN / "kutuphane_vektorleri.bin", dtype=np.int8).reshape(-1, bilgi["boyut"])
    etiket = [e["olay_turu"] for e in json.loads(
        (URETILEN / "kutuphane_etiketleri.json").read_text(encoding="utf-8"))]
    W = np.zeros((len(turler), K.shape[1]), dtype=np.int8)
    for i, t in enumerate(turler):
        satirlar = K[[j for j, e in enumerate(etiket) if e == t]]
        W[i] = np.clip(np.round(satirlar.astype(np.float32).mean(axis=0)), -127, 127)
    return Model(turler, riskler, W, np.zeros(len(turler), dtype=np.int32), kaynak="merkez (geçici)")


# ------------------------------------------------------------------ 3. sınıflandırma
# NE İŞE YARAR: ASIL İŞ: 8-bit vektörden olay türünü ve anlam puanını tam sayılarla hesaplar.
# KULLANAN: siniflandirici_egit, testler.  İLERİDE: servis (Adım 3); simülatörün ölçüsü (T4, Adım 7).
def siniflandir(model: Model, x8: np.ndarray) -> dict:
    """Tek çağrı: 8-bit vektör -> olay türü + anlam puanı. Her adım tam sayı.

    a) 18 skor:   skor[k] = Σ agirlik[k][i] x x8[i] + sapma[k]
    b) kazanan:   en yüksek skor (eşitlikte sırası küçük olan)
    c) puan:      risk[kazanan]

    Aynı türdeki bütün çağrılar aynı puanı alır. Aralarındaki farkı çağrı yönetim sistemi (VY) belirler.
    """
    skor = carp_topla_hizli(model.agirlik, x8) + model.sapma.astype(np.int64)
    k = int(np.argmax(skor))  # eşitlikte küçük indeks kazanır (assembly programları da öyle)
    return {"olay_turu": model.turler[k], "anlam_puani": int(model.riskler[k]), "skorlar": [int(s) for s in skor]}


# NE İŞE YARAR: Çok çağrıyı tek tek siniflandir'dan geçirir.
# KULLANAN: şu an kimse.  İLERİDE: normal gün ve afet benchmark'ları (Adım 11).
def siniflandir_toplu(model: Model, X8: np.ndarray) -> list:
    """Çok çağrı için: siniflandir'ı her satıra uygular (benchmark ve doğrulama için)."""
    return [siniflandir(model, x) for x in X8]
