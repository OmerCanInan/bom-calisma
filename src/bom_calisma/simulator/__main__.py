"""Komut satırı: bir .asm dosyasını çevirir; tek çevrimli çekirdekte ve/veya boru hattında çalıştırır.

  uv run python -m bom_calisma.simulator program.asm           # ikisi birden, karşılaştırmalı
  uv run python -m bom_calisma.simulator program.asm --tek     # yalnızca tek çevrim
  uv run python -m bom_calisma.simulator program.asm --boru    # yalnızca boru hattı + şema
  uv run python -m bom_calisma.simulator program.asm --tahmin yok          # tahmin yöntemi seçimi
"""

import argparse
import sys
from pathlib import Path

from ..assembler import AssemblerHatasi, YAZMACLAR, cevir, komut_seti_yukle
from .bellek import ayarlar_yukle
from .boru_hatti import BoruHatti, sema
from .tek_cevrimli_islemci import Cekirdek

ADLAR = {n: ad for ad, n in YAZMACLAR.items() if not ad.startswith("x") and ad != "fp"}


def main() -> None:
    ap = argparse.ArgumentParser(prog="python -m bom_calisma.simulator")
    ap.add_argument("program", help=".asm dosyası")
    secim = ap.add_mutually_exclusive_group()
    secim.add_argument("--tek", action="store_true", help="yalnızca tek çevrimli çekirdek")
    secim.add_argument("--boru", action="store_true", help="yalnızca boru hattı (şemayla)")
    ap.add_argument("--tahmin", choices=["yok", "2bit"], help="dallanma tahmini (varsayılan: simulator.json)")
    arg = ap.parse_args()

    dosya = Path(arg.program)
    if not dosya.is_file():
        print(f"HATA: '{dosya}' bulunamadı")
        sys.exit(2)
    ks, ayarlar = komut_seti_yukle(), ayarlar_yukle()          # JSON'lar bir kez okunur, herkese verilir
    try:
        program = cevir(dosya.read_text(encoding="utf-8"), ks)
    except AssemblerHatasi as e:
        print("ASSEMBLER HATASI:", e)
        sys.exit(1)

    tek = None if arg.boru else Cekirdek(program, ayarlar, ks).calistir()
    boru = None if arg.tek else BoruHatti(program, ayarlar, ks, tahmin=arg.tahmin).calistir()

    if tek:
        print(f"Tek çevrim : {tek.neden:<6} çevrim {tek.cevrim:>7}, komut {tek.komut_sayisi}, CPI {tek.cpi:.2f}")
    if boru:
        print(f"Boru hattı : {boru.neden:<6} çevrim {boru.cevrim:>7}, komut {boru.komut_sayisi}, CPI {boru.cpi:.2f}"
              f"  (bekleme {boru.bekleme}, boşaltma {boru.bosaltma}, doldurma 4"
              + (f", noron {boru.ek_cevrim}" if boru.ek_cevrim else "") + ")")
        print(f"Bellek     : veri belleği {boru.bellek_okuma} okuma, {boru.bellek_yazma} yazma"
              + (f"; ağırlık belleği {boru.agirlik_okuma} okuma" if boru.agirlik_okuma else ""))
        t = boru.tahmin
        print(f"Tahmin     : {t['yontem']:<10} koşullu dallanma {t['kosullu']}, yanlış {t['yanlis']}, isabet %{100 * t['isabet']:.1f}")
    if tek and boru and tek.yazmaclar != boru.yazmaclar:
        print("UYARI: iki çekirdeğin yazmaçları farklı!")

    son = boru or tek
    print("Sıfır olmayan yazmaçlar:")
    for i, v in enumerate(son.yazmaclar):
        if v:
            print(f"  x{i:<2} {ADLAR[i]:<4} {v:>12}   ({v & 0xFFFFFFFF:#010x})")
    print("En çok çalışan komutlar:", ", ".join(f"{ad} {n}" for ad, n in son.dagilim.most_common(6)))
    if boru and boru.iz:
        print("\nBoru hattı şeması (ilk 24 çevrim; her satır bir getirme, ✗ = çöpe atıldı):")
        print(sema(boru.iz, program.kaynak))
    sys.exit(0 if son.neden == "ecall" else 1)


if __name__ == "__main__":
    main()
