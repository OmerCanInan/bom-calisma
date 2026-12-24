"""RISC-V simülatörü: bellek (bellek.py), tek çevrimli çekirdek (tek_cevrimli_islemci.py), 5 aşamalı boru hattı (boru_hatti.py).

Kullanım:
    from bom_calisma.assembler import cevir
    from bom_calisma.simulator import Cekirdek, BoruHatti
    tek  = Cekirdek(cevir(metin)).calistir()      # CPI = 1, uzun saat
    boru = BoruHatti(cevir(metin)).calistir()     # aynı sonuç, çevrim/bekleme/boşaltma ölçülür

Komut satırı:  uv run python -m bom_calisma.simulator program.asm
"""

from .bellek import Istisna, VeriBellegi, KomutBellegi, ayarlar_yukle  # noqa: F401
from .tek_cevrimli_islemci import KONTROL, Cekirdek, Sonuc  # noqa: F401
from .boru_hatti import BoruHatti, sema  # noqa: F401
