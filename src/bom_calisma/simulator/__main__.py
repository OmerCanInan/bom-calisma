"""Komut satırı: bir .asm dosyasını çevirir, tek çevrimli çekirdekte çalıştırır, sonucu yazar.

  uv run python -m bom_calisma.simulator program.asm
"""

import sys
from pathlib import Path

from ..assembler import AssemblerHatasi, YAZMACLAR, cevir
from .cekirdek import Cekirdek

ADLAR = {n: ad for ad, n in YAZMACLAR.items() if not ad.startswith("x") and ad != "fp"}


def main() -> None:
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        print("Kullanım: python -m bom_calisma.simulator program.asm  (dosya bulunamadı)")
        sys.exit(2)
    try:
        program = cevir(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except AssemblerHatasi as e:
        print("ASSEMBLER HATASI:", e)
        sys.exit(1)
    s = Cekirdek(program).calistir()
    print(f"Bitiş: {s.neden}   çevrim {s.cevrim}, komut {s.komut_sayisi}, CPI {s.cpi:.2f}")
    print("Sıfır olmayan yazmaçlar:")
    for i, v in enumerate(s.yazmaclar):
        if v:
            print(f"  x{i:<2} {ADLAR[i]:<4} {v:>12}   ({v & 0xFFFFFFFF:#010x})")
    print("En çok çalışan komutlar:", ", ".join(f"{ad} {n}" for ad, n in s.dagilim.most_common(6)))
    sys.exit(0 if s.neden == "ecall" else 1)


main()
