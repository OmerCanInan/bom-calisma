"""RISC-V simülatörü: bellek (bellek.py) ve tek çevrimli çekirdek (cekirdek.py).

Kullanım:
    from bom_calisma.assembler import cevir
    from bom_calisma.simulator import Cekirdek
    sonuc = Cekirdek(cevir(metin)).calistir()

Komut satırı:  uv run python -m bom_calisma.simulator program.asm
"""

from .bellek import Istisna, VeriBellegi, KomutBellegi, ayarlar_yukle  # noqa: F401
from .cekirdek import KONTROL, Cekirdek, Sonuc  # noqa: F401
