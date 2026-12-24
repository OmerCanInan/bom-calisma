"""Adım 1 testleri: sayılar ve Python sınıflandırıcı.

Çalıştırma (proje klasöründe):  uv run python tests/test_python_hesabi.py
Her satır "TAMAM" ya da hata mesajı yazar. Sonda geçici modelin doğruluğunu ölçer.
"""

import json
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.tam_sayi_islemleri import (bayt_oku, bayt_yaz, carp_topla, carp_topla_hizli,  # noqa: E402
                                 isaretsiz32, kelime_oku, kelime_yaz, nicemle, sar32)
from bom_calisma.python_siniflandirici import Donusturucu, Model, merkez_modeli, siniflandir  # noqa: E402


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


# ------------------------------------------------------------------ tam_sayi_islemleri.py
kontrol("32-bit taşma: en büyük + 1 = en küçük", sar32(2 ** 31 - 1 + 1) == -(2 ** 31))
kontrol("32-bit: -1 değişmez", sar32(-1) == -1)
kontrol("işaretsiz okuma: -1 -> 4294967295", isaretsiz32(-1) == 2 ** 32 - 1)

bellek = bytearray(16)
bayt_yaz(bellek, 0, -3)
kontrol("-3 bellekte 253 (0xFD) olarak durur", bellek[0] == 0xFD)
kontrol("lb: 253 -> -3", bayt_oku(bellek, 0) == -3)
kontrol("lbu: 253 -> 253", bayt_oku(bellek, 0, isaretli=False) == 253)

kelime_yaz(bellek, 4, 0x12345678)
kontrol("little-endian: 0x12345678 -> 78 56 34 12", list(bellek[4:8]) == [0x78, 0x56, 0x34, 0x12])
kontrol("sw + lw geri aynı sayıyı verir", kelime_oku(bellek, 4) == 0x12345678)
kelime_yaz(bellek, 8, -5)
kontrol("eksi sayı da sw + lw ile korunur", kelime_oku(bellek, 8) == -5)

kontrol("nicemle: 0.0412 x 217.5 -> 9", nicemle(np.array([0.0412]), 217.5)[0] == 9)
kontrol("nicemle: sınırı aşan 127'ye kırpılır", nicemle(np.array([5.0, -5.0]), 217.5).tolist() == [127, -127])

rng = np.random.default_rng(112)
A = rng.integers(-127, 128, size=(18, 128), dtype=np.int8)
x = rng.integers(-127, 128, size=128, dtype=np.int8)
kontrol("çarp-topla: adım adım = numpy (18 satır)",
        all(carp_topla(A[k], x) == carp_topla_hizli(A, x)[k] for k in range(18)))
uc = np.full(128, 127, dtype=np.int8)
kontrol("çarp-topla en kötü durum (127x127x128 = 2_064_512) 32 bite sığar",
        carp_topla(uc, uc) == 127 * 127 * 128)

# ------------------------------------------------------------------ python_siniflandirici.py
model = merkez_modeli()
kontrol("model: 18 x 128 int8", model.agirlik.shape == (18, 128) and model.agirlik.dtype == np.int8)
sonuc = siniflandir(model, x)
kontrol("sonuç: 18 skor, puan 0..100", len(sonuc["skorlar"]) == 18 and 0 <= sonuc["anlam_puani"] <= 100)
kontrol("acil olmayan çağrı baskınsa puan düşük (< 15)", siniflandir(model, model.agirlik[17])["anlam_puani"] < 15)

# puan = kazanan türün riski; diğer türlerin skoru ne kadar yakın olursa olsun puana karışmaz (belge 3.3.5)
ornek = Model(["yangin", "kavga", "gurultu"], np.array([90, 60, 15]),
              np.array([[12, 3, 15, -4], [9, -2, 14, 1], [-6, 8, 4, 10]], dtype=np.int8),
              np.array([10, -3, 5], dtype=np.int32))
vektor = np.array([10, -5, 20, 0], dtype=np.int8)
s = siniflandir(ornek, vektor)
kontrol("belgedeki elle çözülmüş örnek: skorlar 415, 377, -15; yangın, puan 90",
        (s["skorlar"], s["olay_turu"], s["anlam_puani"]) == ([415, 377, -15], "yangin", 90))
ornek.sapma[1] = 34            # kavga 414: yangından yalnızca 1 eksik
s = siniflandir(ornek, vektor)
kontrol("skor farkı 1 iken de puan kazananın riski (90)", s["skorlar"][1] == 414 and s["anlam_puani"] == 90)
ornek.sapma[1] = 35            # kavga 415: eşit
kontrol("eşit skorda sırası küçük olan kazanır (yangın, 90)", siniflandir(ornek, vektor)["anlam_puani"] == 90)

# ------------------------------------------------------------------ uçtan uca ölçüm (önbellek varsa)
onbellek = KOK / "veri" / "onbellek" / "ham_vektorler.npz"
if not onbellek.exists():
    print("ATLANDI  doğruluk ölçümü (veri/onbellek/ham_vektorler.npz yok; önce hazirlik/vektor_hazirla.py)")
    sys.exit(0)

kut = json.loads((KOK / "veri" / "olay_kutuphanesi.json").read_text(encoding="utf-8"))["ornekler"]
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
X = np.load(onbellek)["vektorler"].astype(np.float32)[len(kut):]  # ilk 52 satır kütüphane
d = Donusturucu.yukle()
dog = [i for i, c in enumerate(cag) if c["bolum"] == "dogrulama"]
X8 = d.vektore_cevir(X[dog])
dogru = sum(siniflandir(model, X8[j])["olay_turu"] == cag[i]["beklenen"]["olay_turu"]
            for j, i in enumerate(dog))
print(f"\nGeçici model (tür ortalamaları), doğrulama bölümü: {dogru}/{len(dog)} = %{100 * dogru / len(dog):.1f}")
print("Karşılaştırma: en yakın örnek yöntemi %76.2 (193 çağrı). AI-6 hedefi %80.")

i = dog[0]
s = siniflandir(model, X8[0])
print(f"\nÖrnek: {cag[i]['id']}  \"{cag[i]['metin'][:60]}...\"")
print(f"  beklenen: {cag[i]['beklenen']['olay_turu']}  bulunan: {s['olay_turu']}  "
      f"puan: {s['anlam_puani']}")
