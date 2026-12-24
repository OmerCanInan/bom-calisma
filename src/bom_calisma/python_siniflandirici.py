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
  kaydirma    int             skor farkını tablo adımına çeviren sağa kaydırma miktarı
  us_tablosu  256 int         e^(-fark) değerlerinin tam sayı karşılığı (işlemcide üs alma yok)
"""

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from .tam_sayi_islemleri import carp_topla_hizli, nicemle

KOK = Path(__file__).resolve().parents[2]
URETILEN = KOK / "veri" / "uretilen"
MODEL_DOSYA = URETILEN / "siniflandirici.npz"

TABLO_BOYU = 256  # üs tablosunun satır sayısı
BIR = 256         # "1.0"ın tam sayı karşılığı: olasılıkları 0..256 arasında tutarız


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
# NE İŞE YARAR: e^(-d/8) değerlerini 256'lık tam sayı tablosu olarak hazırlar (işlemci üs alamaz).
# KULLANAN: siniflandirici_egit, merkez_modeli.  İLERİDE: tablo simülatör belleğine yüklenir (Adım 7).
def us_tablosu_uret(adim: float = 1 / 8) -> np.ndarray:
    """tablo[d] = 256 x e^(-d x adim). d büyüdükçe değer küçülür, sonda 0'a iner.

    Neden tablo? Olasılık hesabında e^x gerekiyor ama işlemcimiz üs alamaz.
    256 değeri önceden hesaplayıp belleğe koyarız, işlemci sadece tablodan okur.
    """
    d = np.arange(TABLO_BOYU)
    return np.round(BIR * np.exp(-d * adim)).astype(np.int64)


# NE İŞE YARAR: Sınıflandırıcının bütün parçalarını (ağırlık, sapma, tablo, türler, riskler) bir arada tutar.
# KULLANAN: siniflandirici_egit, siniflandir, testler.  İLERİDE: servis, simülatör (Adım 3, 7).
@dataclass
class Model:
    turler: list           # 18 kod, siniflar.json sırasıyla
    riskler: np.ndarray    # (18,) 0..100
    agirlik: np.ndarray    # (18, 128) int8
    sapma: np.ndarray      # (18,) int32
    kaydirma: int
    us_tablosu: np.ndarray  # (256,)
    kaynak: str = ""        # "merkez (geçici)" ya da "AI-6"

    # NE İŞE YARAR: Modeli veri/uretilen/siniflandirici.npz dosyasına yazar.
    # KULLANAN: siniflandirici_egit.
    def kaydet(self, dosya: Path = MODEL_DOSYA) -> None:
        np.savez(dosya, agirlik=self.agirlik, sapma=self.sapma, kaydirma=self.kaydirma,
                 us_tablosu=self.us_tablosu, kaynak=self.kaynak)

    # NE İŞE YARAR: Modeli siniflandirici.npz'den okur; türleri ve riskleri siniflar.json'dan alır.
    # KULLANAN: test_egitilmis_model.  İLERİDE: servis açılışı (Adım 3).
    @classmethod
    def yukle(cls, dosya: Path = MODEL_DOSYA) -> "Model":
        d = np.load(dosya)
        turler, riskler = _siniflar()
        return cls(turler, riskler, d["agirlik"], d["sapma"], int(d["kaydirma"]),
                   d["us_tablosu"], str(d["kaynak"]))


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
    return Model(turler, riskler, W, np.zeros(len(turler), dtype=np.int32),
                 kaydirma=8, us_tablosu=us_tablosu_uret(), kaynak="merkez (geçici)")


# ------------------------------------------------------------------ 3. sınıflandırma
# NE İŞE YARAR: ASIL İŞ: 8-bit vektörden olay türünü ve anlam puanını tam sayılarla hesaplar.
# KULLANAN: siniflandirici_egit, testler.  İLERİDE: servis (Adım 3); simülatörün ölçüsü (T4, Adım 7).
def siniflandir(model: Model, x8: np.ndarray) -> dict:
    """Tek çağrı: 8-bit vektör -> olay türü + anlam puanı. Her adım tam sayı.

    a) 18 skor:      skor[k] = Σ agirlik[k][i] x x8[i] + sapma[k]
    b) kazanan:      en yüksek skor
    c) olasılıklar (softmax), tablo ile:
                       fark[k] = (en_yuksek - skor[k]) >> kaydirma   (en fazla 255)
                       e[k]    = us_tablosu[fark[k]]                 (kazanan için 256)
       güven:          kazananın olasılığı = 256 x 256 / Σe          (0..256)
    d) puan:         BEKLENEN RİSK = Σ(e[k] x risk[k]) / Σe          (0..100)
                     Her türün riski, o türün olasılığıyla ağırlıklandırılır. Model kalp krizi
                     ile nefes darlığı arasında kararsızsa ikisi de yüksek riskli olduğu için
                     puan yüksek kalır; "acil_degil" (acil olmayan çağrı) baskınsa puan 0'a yaklaşır.
                     Not: bu, VY'deki asılsızlık tahmininden (AI-2) ayrıdır.
                     (Eski formül risk x güven, doğru bulunan kritik çağrıları SARI'ya
                     düşürüyordu: 16 Aralık ölçümü, 107 KIRMIZI çağrıdan 81'i.)
    """
    skor = carp_topla_hizli(model.agirlik, x8) + model.sapma.astype(np.int64)
    k = int(np.argmax(skor))  # eşitlikte küçük indeks kazanır (simülatör de öyle yapmalı)
    fark = np.minimum((skor[k] - skor) >> model.kaydirma, TABLO_BOYU - 1)
    toplam_e = int(model.us_tablosu[fark].sum())
    guven = (BIR * BIR) // toplam_e
    puan = int((model.us_tablosu[fark] * model.riskler).sum()) // toplam_e
    return {"olay_turu": model.turler[k], "anlam_puani": puan, "guven": guven,
            "skorlar": [int(s) for s in skor]}


# NE İŞE YARAR: Çok çağrıyı tek tek siniflandir'dan geçirir.
# KULLANAN: şu an kimse.  İLERİDE: normal gün ve afet benchmark'ları (Adım 11).
def siniflandir_toplu(model: Model, X8: np.ndarray) -> list:
    """Çok çağrı için: siniflandir'ı her satıra uygular (benchmark ve doğrulama için)."""
    return [siniflandir(model, x) for x in X8]
