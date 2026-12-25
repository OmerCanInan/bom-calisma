"""Satır nöronu: noron komutunu yapan birim (belge 3.7).

    noron rd, rs1, rs2      rd = Σ vektör[rs1 + i] × ağırlık[rs2 + i],  i = 0..127

Bir olay türünün 128 çarp-toplamını tek komutla yapar. Vektör veri belleğinden, ağırlık birimin kendi
belleğinden okunur; iki okuma bu sayede aynı çevrime sığar.

İçeride üç kademe üst üste çalışır (küçük bir boru hattı):

    çevrim:   1        2      3      4      …   33     34     35     36
    oku                p1     p2     p3         p32
    çarp                      p1     p2         p31    p32
    topla                            p1         p30    p31    p32
              başla                                                  toplam hazır

p = paket: 4 sayı. 128 sayı = 32 paket → 1 + 32 + 2 + 1 = 36 çevrim.
1. çevrimde bellek okunmaz: öndeki komut o sırada Bellek aşamasında olabilir.
"""

from ..tam_sayi_islemleri import bayt_yaz, kelime_oku, kelime_yaz, sar32
from .bellek import Istisna

PAKET = 4      # bir okumada gelen sayı (bayt)


# NE İŞE YARAR: Nöronun kendi belleği: ağırlıkların kopyası. Veri belleğinin başına (0..boyut) yapılan her
#   YAZMA aynı adresle buraya da yazılır (yansıtma). Kopya, ağırlıkları okuyup yerine geri yazan kısa bir
#   programla oluşur (program/agirlik_kopyala.asm). Çağrılar arasında silinmez.
# KULLANAN: iki işlemci (sakla komutlarında), SatirNoronu.
class AgirlikBellegi:
    def __init__(self, boyut: int):
        self.boyut = boyut
        self.bayt = bytearray(boyut)

    def yansit(self, adres: int, boy: int, deger: int) -> None:
        if adres + boy > self.boyut:          # başka bir adres: bu bellekte karşılığı yok
            return
        if boy == 1:
            bayt_yaz(self.bayt, adres, deger)
        elif boy == 4:
            kelime_yaz(self.bayt, adres, deger)
        else:
            self.bayt[adres:adres + 2] = (deger & 0xFFFF).to_bytes(2, "little")

    def oku(self, adres: int, pc: int = None) -> int:
        if not 0 <= adres <= self.boyut - PAKET:
            raise Istisna(f"noron: ağırlık belleği dışı: {adres:#x}", pc)
        return kelime_oku(self.bayt, adres)


# NE İŞE YARAR: 4 çarpıcı: iki paketin 4'er işaretli baytını karşılıklı çarpıp toplar.
#   Bayt 0 en sağdaki (little-endian: bellekte en küçük adresteki sayı).
# KULLANAN: dot4 komutu (ALU) ve SatirNoronu.
def dot4(a: int, b: int) -> int:
    toplam = 0
    for serit in range(PAKET):
        x = (a >> (8 * serit)) & 0xFF
        y = (b >> (8 * serit)) & 0xFF
        toplam += (x - 256 if x > 127 else x) * (y - 256 if y > 127 else y)
    return sar32(toplam)


# NE İŞE YARAR: Birimin kendisi. basla() = 1. çevrim; sonra her ilerle() bir çevrim.
#   bitti olunca toplam hazırdır. Çevrim sayısı bir formülden değil, bu akıştan çıkar.
# KULLANAN: BoruHatti (EX aşaması), Cekirdek.
class SatirNoronu:
    def __init__(self, veri, agirlik: AgirlikBellegi, uzunluk: int):
        self.veri, self.agirlik, self.uzunluk = veri, agirlik, uzunluk
        self.bitti = True
        self.okuma = 0                         # toplam paket okuması (iki bellekten birer tane)

    # 1. çevrim: adresler alınır, toplam sıfırlanır.
    def basla(self, vektor_adresi: int, agirlik_adresi: int, pc: int = None) -> None:
        if vektor_adresi % PAKET or agirlik_adresi % PAKET:
            raise Istisna("noron: iki adres de 4'ün katı olmalı", pc)
        self.v, self.w, self.pc = vektor_adresi, agirlik_adresi, pc
        self.sayac = 0                         # okunan sayı
        self.okunan = self.carpim = None       # kademeler arasındaki kayıtlar (None = boş)
        self.toplam = 0
        self.bitti = False

    # Bir çevrim. Kademeler sondan başa işlenir: her biri bir öncekinin GEÇEN çevrimdeki sonucunu alır.
    def ilerle(self) -> None:
        if self.sayac == self.uzunluk and self.okunan is None and self.carpim is None:
            self.bitti = True                  # son çevrim: toplam hazır
            return
        if self.carpim is not None:            # topla
            self.toplam = sar32(self.toplam + self.carpim)
        self.carpim = dot4(*self.okunan) if self.okunan is not None else None      # çarp
        self.okunan = None                                                         # oku
        if self.sayac < self.uzunluk:
            self.okunan = (self.veri.oku(self.v + self.sayac, PAKET, True, self.pc),
                           self.agirlik.oku(self.w + self.sayac, self.pc))
            self.sayac += PAKET
            self.okuma += 1
