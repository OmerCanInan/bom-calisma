"""İşlemcinin sayılarla çalışma biçimini Python'da taklit eden küçük yardımcılar.

Neden gerekli?
  Python'da tam sayılar sınırsızdır: 2_000_000_000 + 2_000_000_000 = 4_000_000_000.
  Bizim işlemcimizde (RISC-V, 32 bit) aynı toplama taşar ve eksi bir sayı çıkar.
  Simülatör ve Python referansı işlemciyle AYNI sonucu vermek zorunda (test T4),
  bu yüzden her hesap bu dosyadaki kurallardan geçer.

Bu dosyayı kullananlar:
  referans.py        -> nicemle, carp_topla
  simülatör (Adım 5) -> sar32, bayt_oku/yaz, kelime_oku/yaz
  assembler (Adım 4) -> sar32 (sabit sayıları bitlere çevirirken)
"""

import numpy as np

# ------------------------------------------------------------------ sınırlar
# 8 bitlik işaretli sayı -128..127 tutabilir. Biz -127..127 kullanıyoruz (simetrik):
# böylece bir sayının eksisi her zaman sığar (-(-128) = 128 sığmazdı).
INT8_ALT, INT8_UST = -127, 127

# 32 bitlik işaretli yazmaç: yaklaşık ±2,1 milyar.
INT32_ALT, INT32_UST = -(2 ** 31), 2 ** 31 - 1


# ------------------------------------------------------------------ 32-bit taşma
def sar32(x: int) -> int:
    """Bir sayıyı 32 bitlik işaretli yazmaca sığdırır, sığmazsa işlemci gibi "sarar".

    Kilometre sayacı gibi düşün: en büyük değeri geçince en küçük değerden devam eder.
      sar32(2_147_483_647 + 1) == -2_147_483_648
      sar32(-1)                == -1   (değişmez, zaten sığıyor)
    """
    return ((x + 2 ** 31) % 2 ** 32) - 2 ** 31


def isaretsiz32(x: int) -> int:
    """Aynı 32 biti işaretsiz okur: -1 -> 4_294_967_295. (sltu, bltu gibi komutlar için)"""
    return x % 2 ** 32


# ------------------------------------------------------------------ bayt <-> sayı
# Bellek yalnızca 0..255 arası baytlar tutar. -3 gibi bir sayı bellekte 253 (0xFD) olarak durur.
# "Bu bayt işaretli mi okunacak?" sorusunun cevabını komut verir: lb işaretli, lbu işaretsiz.

def bayta_cevir(x: int) -> int:
    """Sayının son 8 bitini alır: -3 -> 253."""
    return x & 0xFF


def bayttan_sayiya(b: int, isaretli: bool = True) -> int:
    """Baytı sayıya çevirir: 253 -> -3 (işaretli) ya da 253 (işaretsiz)."""
    if isaretli and b >= 128:
        return b - 256
    return b


# ------------------------------------------------------------------ bellek okuma/yazma
# RISC-V little-endian'dır: 32 bitlik bir sayının KÜÇÜK baytı önce yazılır.
#   0x12345678 -> bellekte [0x78, 0x56, 0x34, 0x12]

def bayt_yaz(bellek: bytearray, adres: int, x: int) -> None:
    """sb komutu: sayının son 8 bitini belleğe yazar."""
    bellek[adres] = bayta_cevir(x)


def bayt_oku(bellek: bytearray, adres: int, isaretli: bool = True) -> int:
    """lb (işaretli) / lbu (işaretsiz) komutu."""
    return bayttan_sayiya(bellek[adres], isaretli)


def kelime_yaz(bellek: bytearray, adres: int, x: int) -> None:
    """sw komutu: 32 bitlik sayıyı 4 bayt olarak, küçük bayt önce yazar."""
    bellek[adres:adres + 4] = (x % 2 ** 32).to_bytes(4, "little")


def kelime_oku(bellek: bytearray, adres: int) -> int:
    """lw komutu: 4 baytı okuyup 32 bitlik işaretli sayıya çevirir."""
    return int.from_bytes(bellek[adres:adres + 4], "little", signed=True)


# ------------------------------------------------------------------ nicemleme
def nicemle(vektor: np.ndarray, olcek: float) -> np.ndarray:
    """Küsuratlı vektörü 8 bitlik tam sayılara çevirir.

      0.0412 x 217.5 = 8.96 -> yuvarla -> 9
    Sınırı aşan değerler -127..127'ye kırpılır.
    """
    return np.clip(np.round(vektor * olcek), INT8_ALT, INT8_UST).astype(np.int8)


def geri_cevir(q: np.ndarray, olcek: float) -> np.ndarray:
    """nicemle'nin tersi (yaklaşık): 9 / 217.5 = 0.0414. Kaybı ölçmek için."""
    return q.astype(np.float32) / olcek


# ------------------------------------------------------------------ çarp-topla
def carp_topla(a, b) -> int:
    """İki int8 dizinin çarp-toplamı, İŞLEMCİNİN YAPTIĞI GİBİ adım adım.

    Her çarpım en fazla 127 x 127 = 16_129'dur; 128 tanesinin toplamı ±2 milyon civarı,
    yani 32 bite rahat sığar. Yine de her adımda sar32 uygularız, çünkü işlemci de öyle yapar.
    Yavaştır; doğruluk kontrolü için kullanılır. Hızlı sürümü: carp_topla_hizli.
    """
    toplam = 0
    for x, y in zip(a, b):
        toplam = sar32(toplam + sar32(int(x) * int(y)))
    return toplam


def carp_topla_hizli(A: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Matrisin her satırı için çarp-topla, numpy ile tek seferde.

    int64'te hesaplayıp sonunda 32 bite sararız. Ara toplamlar 32 biti hiç geçmediği için
    sonuç carp_topla ile birebir aynıdır (test_adim1.py bunu kontrol eder).
    """
    s = A.astype(np.int64) @ x.astype(np.int64)
    return ((s + 2 ** 31) % 2 ** 32 - 2 ** 31).astype(np.int64)
