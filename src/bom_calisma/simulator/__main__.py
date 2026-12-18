"""Komut satırı: bir .asm dosyasını çevirir; tek çevrimli çekirdekte ve boru hattında çalıştırır.

  uv run python -m bom_calisma.simulator program.asm
"""

import sys
from pathlib import Path

from ..assembler import AssemblerHatasi, YAZMACLAR, cevir
from .boru_hatti import BoruHatti, sema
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
    tek = Cekirdek(program).calistir()
    boru = BoruHatti(program).calistir()
    print(f"Tek çevrim : {tek.neden:<6} çevrim {tek.cevrim:>7}, komut {tek.komut_sayisi}, CPI {tek.cpi:.2f}")
    print(f"Boru hattı : {boru.neden:<6} çevrim {boru.cevrim:>7}, komut {boru.komut_sayisi}, CPI {boru.cpi:.2f}"
          f"  (bekleme {boru.bekleme}, boşaltma {boru.bosaltma}, doldurma 4)")
    if tek.yazmaclar != boru.yazmaclar:
        print("UYARI: iki çekirdeğin yazmaçları farklı!")
    print("Sıfır olmayan yazmaçlar:")
    for i, v in enumerate(boru.yazmaclar):
        if v:
            print(f"  x{i:<2} {ADLAR[i]:<4} {v:>12}   ({v & 0xFFFFFFFF:#010x})")
    print("En çok çalışan komutlar:", ", ".join(f"{ad} {n}" for ad, n in boru.dagilim.most_common(6)))
    if boru.iz:
        print("\nBoru hattı şeması (ilk 24 çevrim; her satır bir getirme, ✗ = çöpe atıldı):")
        print(sema(boru.iz, program.kaynak))
    sys.exit(0 if boru.neden == "ecall" else 1)


main()
