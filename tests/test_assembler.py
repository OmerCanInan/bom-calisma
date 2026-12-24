"""Adım 4 testleri: komut seti ve assembler (T2).

Çalıştırma (proje klasöründe):  uv run python tests/test_assembler.py

Üç tür kanıt:
  1. Elle hesaplanmış kodlamalar (RISC-V belgesindeki bit düzeninden).
  2. RARS ile birebir karşılaştırma: aynı program iki assembler'dan geçer, makine kodları
     ve veri baytları aynı olmalı. (Java ve araclar/rars1_6.jar yoksa bu kısım ATLANIR.)
  3. Hatalı programlar doğru satır numarasıyla reddedilmeli.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import AssemblerHatasi, cevir, komut_seti_yukle, ust_alt  # noqa: E402

RARS = KOK / "araclar" / "rars1_6.jar"


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


def tek(satir):
    return cevir(".text\n" + satir).komutlar


ks = komut_seti_yukle(ozel=False)          # yalnızca standart komutlar; dot4/vdotm RARS'ta yok (test_ozel_komutlar)
kontrol(f"komut_seti.json okunuyor ({len(ks)} temel komut)", len(ks) == 39)

# ------------------------------------------------------------------ 1. elle hesaplanmış
ELLE = {
    "add x1, x2, x3":    0x003100B3,   # R: 0000000 00011 00010 000 00001 0110011
    "addi x5, x0, -1":   0xFFF00293,   # I: imm=111111111111 (−1)
    "sw x5, 8(x2)":      0x00512423,   # S: imm 8 ikiye bölünür: [11:5]=0, [4:0]=01000
    "mul x10, x11, x12": 0x02C58533,   # R, funct7 = 0000001
    "lui x1, 0x12345":   0x123450B7,   # U
    "ecall":             0x00000073,
    "beq x0, x0, 0":     0x00000063,   # B, uzaklık 0
    "jal x0, 0":         0x0000006F,   # J, uzaklık 0
}
for satir, beklenen in ELLE.items():
    gelen = tek(satir)
    kontrol(f"elle: {satir:<18} → {beklenen:08x}", gelen == [beklenen])

# ------------------------------------------------------------------ 2. RARS ile karşılaştırma
uzak = "\n".join("  nop" for _ in range(1020))     # dallanma sınırına (±4 KB) yakın mesafe
GENIS = f"""
# Bütün temel komutlar, sözde komutlar ve sınır değerleri
.text
basla:
  add  t0, t1, t2
  sub  s0, s1, s2
  and  a0, a1, a2
  or   a3, a4, a5
  xor  a6, a7, t3
  sll  t4, t5, t6
  srl  x1, x2, x3
  sra  x31, x30, x29
  slt  s3, s4, s5
  sltu s6, s7, s8
  mul  s9, s10, s11
  addi t0, t0, -2048
  addi t0, t0, 2047
  andi t1, t2, 0xFF
  ori  t1, t2, -1
  xori t1, t2, 0x555
  slti t1, t2, -7
  sltiu t1, t2, 100
  slli t0, t1, 0
  srli t0, t1, 31
  srai t0, t1, 7
  lb   a0, -1(sp)
  lh   a0, 2(sp)
  lw   a0, 2044(sp)
  lbu  a0, 0(gp)
  lhu  a0, -2048(sp)
  sb   a1, -2048(sp)
  sh   a1, 6(sp)
  sw   a1, 2047(sp)
  lui  t0, 0
  lui  t0, 0xFFFFF
  auipc t1, 0x800
geri:
  beq  t0, t1, geri
  bne  t0, t1, ileri
  blt  t0, t1, basla
  bge  t0, t1, ileri
  bltu t0, t1, geri
  bgeu t0, t1, ileri
  jal  ra, alt_program
  jal  alt_program
  jalr ra, t0, 4
  jalr t1, -8(t0)
ileri:
  nop
  mv   a0, a1
  not  a0, a1
  neg  a0, a1
  li   a0, 0
  li   a0, -2048
  li   a0, 2047
  li   a0, 2048
  li   a0, -2049
  li   a0, 0x1000
  li   a0, 0x12345FFF
  li   a0, 0x7FFFFFFF
  li   a0, -2147483648
  beqz a0, ileri
  bnez a0, geri
  bgt  a0, a1, ileri
  ble  a0, a1, geri
  j    son
alt_program:
  jr   ra
  ret
  beq  x0, x0, cok_uzak
{uzak}
cok_uzak:
  bne  x0, x0, alt_program
son:
  ecall

.data
baytlar: .byte 1, -1, 127, -128
yarim:   .half 2, -2
kelime:  .word 0x12345678, -1, 2147483647
bosluk:  .space 3
         .word 9
         .align 3
hizali:  .byte 5
"""

kontrol("test programı bütün temel komutları içeriyor",
        all(any(s.split()[0] == ad for s in GENIS.splitlines() if s.split()) for ad in ks))

java = shutil.which("java")
if java is None or not RARS.exists():
    print("ATLANDI RARS karşılaştırması (java ya da araclar/rars1_6.jar yok)")
else:
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "p.asm").write_text(GENIS, encoding="utf-8")
        cikti = subprocess.run(
            # Varsayılan bellek düzeni: dallanma/atlama göreli olduğu için makine kodu başlangıç adresinden bağımsız.
            [java, "-jar", str(RARS), "a", "nc",
             "dump", ".text", "HexText", str(d / "t.txt"), "dump", ".data", "HexText", str(d / "v.txt"), str(d / "p.asm")],
            capture_output=True, text=True, timeout=120)
        kontrol("RARS programı hatasız çevirdi", (d / "t.txt").exists() or print(cikti.stdout[-800:]))
        rars_komut = [int(x, 16) for x in (d / "t.txt").read_text().split()]
        rars_veri = b"".join(int(x, 16).to_bytes(4, "little") for x in (d / "v.txt").read_text().split())

    p = cevir(GENIS)
    farkli = [(i, a, b) for i, (a, b) in enumerate(zip(p.komutlar, rars_komut)) if a != b]
    for i, a, b in farkli[:5]:
        print(f"       adres {4 * i:#06x}: biz {a:08x}, RARS {b:08x}  ← {p.kaynak[i][1]}")
    kontrol(f"makine kodu RARS ile birebir aynı ({len(p.komutlar)} komut)",
            len(p.komutlar) == len(rars_komut) and not farkli)
    kontrol(f"veri baytları RARS ile birebir aynı ({len(p.veri)} bayt)",
            rars_veri[:len(p.veri)] == bytes(p.veri) and not any(rars_veri[len(p.veri):]))

# ------------------------------------------------------------------ la ve veri etiketleri (Harvard: mutlak adres)
p = cevir(""".data
x:  .word 1
    .space 0x8FC
y:  .word x, y
.text
    la t0, x
    la t1, y
""")
kontrol("veri etiketleri doğru adreste (x=0, y=0x900)", p.etiketler["x"] == 0 and p.etiketler["y"] == 0x900)
kontrol("la t0, x → lui t0, 0 + addi t0, t0, 0", p.komutlar[:2] == [0x000002B7, 0x00028293])
ust, alt = ust_alt(0x900)
kontrol("la t1, y → lui 1 + addi −0x700 (toplamı 0x900)", (ust, alt) == (1, -0x700) and (ust << 12) + alt == 0x900)
kontrol(".word içindeki etiket adresle dolduruldu", p.veri[0x900:0x908] == bytes([0, 0, 0, 0, 0, 9, 0, 0]))
kontrol("her komutun kaynak satırı biliniyor", [s for s, _ in p.kaynak] == [6, 6, 7, 7])

# ------------------------------------------------------------------ 3. hatalı programlar
HATALI = [
    (".text\n  addi t0, t0, 1\n  topla t0, t1, t2", 3, "bilinmeyen komut"),
    (".text\n  add t0, t1, t9", 2, "bilinmeyen yazmaç"),
    (".text\n  j yok_boyle", 2, "tanımsız etiket"),
    (".text\na:\na:\n  nop", 3, "iki kez"),
    (".text\n  addi t0, t0, 2048", 2, "sınırın dışında"),
    (".text\n  slli t0, t0, 32", 2, "sınırın dışında"),
    (".text\n  add t0, t1", 2, "3 işlenen"),
    (".text\n  lw t0, t1", 2, "sayı(yazmaç)"),
    (".text\n  beq x0, x0, uzak\n" + "\n".join("  nop" for _ in range(1100)) + "\nuzak: nop", 2, "dallanma uzaklığı"),
    (".data\n  add t0, t1, t2", 2, ".data bölümünde"),
    (".text\n  .word 5", 2, "yalnızca .data"),
    (".text\n  li t0, 12abc", 2, "sayı bekleniyordu"),
]
for metin, satir_no, parca in HATALI:
    try:
        cevir(metin)
        dogru = False
    except AssemblerHatasi as e:
        dogru = e.satir_no == satir_no and parca in e.mesaj
    kontrol(f"hatalı program reddedildi: {parca} ({satir_no}. satır)", dogru)
