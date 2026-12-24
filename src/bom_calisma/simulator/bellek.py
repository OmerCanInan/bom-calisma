"""Simülatörün belleği (Adım 5).

Harvard yapısı: komut belleği ve veri belleği ayrıdır, ikisi de 0 adresinden başlar.
  - Komut belleği: 32-bit kelimeler (assembler'ın çıktısı), yalnızca okunur.
  - Veri belleği:  bayt dizisi, little-endian (en küçük bayt en küçük adreste; RISC-V ve RARS böyle).

Hatalı erişim (sınır dışı, hizasız adres) işlemcide bir İSTİSNA'dır: program durur, neden bildirilir.
"""

import json
from pathlib import Path

from ..tam_sayi_islemleri import bayt_oku, bayt_yaz, kelime_oku, kelime_yaz

KOK = Path(__file__).resolve().parents[3]
AYARLAR = KOK / "ayarlar" / "simulator.json"


# NE İŞE YARAR: İşlemcinin durmasına yol açan hatalar (istisnalar): hangi komutta, neden.
# KULLANAN: bellek ve çekirdek.  İLERİDE: boru hattı (Adım 6) aynı istisnaları kullanır.
class Istisna(Exception):
    def __init__(self, neden: str, pc: int = None):
        super().__init__(neden if pc is None else f"pc={pc:#06x}: {neden}")
        self.neden, self.pc = neden, pc


# NE İŞE YARAR: simulator.json'u okur (bellek boyutları, veri yerleşimi, çevrim sınırı).
# KULLANAN: KomutBellegi, VeriBellegi, tek_cevrimli_islemci.  İLERİDE: Adım 7 programı veri yerleşimini buradan alır.
def ayarlar_yukle(dosya: Path = AYARLAR) -> dict:
    return json.loads(dosya.read_text(encoding="utf-8"))


# NE İŞE YARAR: Komutları tutar; pc'ye göre komut getirir (IF aşaması).
# KULLANAN: tek_cevrimli_islemci.
class KomutBellegi:
    def __init__(self, komutlar: list, boyut: int):
        if 4 * len(komutlar) > boyut:
            raise Istisna(f"program komut belleğine sığmıyor ({4 * len(komutlar)} > {boyut} bayt)")
        self.komutlar, self.boyut = list(komutlar), boyut

    def getir(self, pc: int) -> int:
        if pc % 4:
            raise Istisna("hizasız komut adresi", pc)
        if not 0 <= pc < 4 * len(self.komutlar):
            raise Istisna("program dışına çıkıldı (ecall'a ulaşmadan)", pc)
        return self.komutlar[pc // 4]


# NE İŞE YARAR: Veriyi tutar; 1, 2 ve 4 baytlık okuma/yazma (lb/lh/lw, sb/sh/sw).
# KULLANAN: tek_cevrimli_islemci.  İLERİDE: Adım 7'de ağırlıklar ve çağrı vektörü buraya yüklenir.
class VeriBellegi:
    def __init__(self, boyut: int, baslangic: bytes = b""):
        if len(baslangic) > boyut:
            raise Istisna(f"veri belleğe sığmıyor ({len(baslangic)} > {boyut} bayt)")
        self.bayt = bytearray(boyut)
        self.bayt[:len(baslangic)] = baslangic

    def _denetle(self, adres: int, boy: int, pc: int):
        if not 0 <= adres <= len(self.bayt) - boy:
            raise Istisna(f"veri belleği dışı: {adres:#x}", pc)
        if adres % boy:
            raise Istisna(f"hizasız {boy} baytlık erişim: {adres:#x}", pc)   # RARS da reddeder

    def oku(self, adres: int, boy: int, isaretli: bool = True, pc: int = None) -> int:
        self._denetle(adres, boy, pc)
        if boy == 1:
            return bayt_oku(self.bayt, adres, isaretli)
        if boy == 4:
            return kelime_oku(self.bayt, adres)
        return int.from_bytes(self.bayt[adres:adres + 2], "little", signed=isaretli)

    def yaz(self, adres: int, boy: int, deger: int, pc: int = None) -> None:
        self._denetle(adres, boy, pc)
        if boy == 1:
            bayt_yaz(self.bayt, adres, deger)
        elif boy == 4:
            kelime_yaz(self.bayt, adres, deger)
        else:
            self.bayt[adres:adres + 2] = (deger & 0xFFFF).to_bytes(2, "little")
