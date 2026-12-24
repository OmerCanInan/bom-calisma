"""Adım 6 testleri: 5 aşamalı boru hattı (T3).

Çalıştırma (proje klasöründe):  uv run python tests/test_boru_hatti.py

Kanıtlar:
  1. Doğruluk: boru hattı her programda tek çevrimli çekirdekle AYNI yazmaç ve belleği bırakır.
     (Elle yazılmış programlar + çakışmaları zorlayan 300 rastgele program.)
  2. Zamanlama: çevrim, bekleme, boşaltma sayıları elle hesaplananla aynı.
       çevrim = komut + 4 (doldurma) + bekleme + boşaltma
  3. Şema: load-use örneğinde ders kitabındaki tablo birebir çıkar.
  4. İstisna: yanlış yoldaki geçersiz komut hata vermez (çöpe gider); doğru yoldaki verir.
Bu test Adım 6'nın davranışını sınar: dallanma tahmini KAPALI (tahmin="yok"). Tahmin: test_dallanma_tahmini.py.
"""

import json
import random
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import YAZMACLAR, Program, cevir  # noqa: E402
from bom_calisma.simulator import BoruHatti, Cekirdek  # noqa: E402


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


def iki_cekirdek(metin, yonlendirme=True):
    p = cevir(metin)
    tek = Cekirdek(p)
    t = tek.calistir()
    boru = BoruHatti(p, yonlendirme=yonlendirme, tahmin="yok")
    b = boru.calistir()
    ayni = t.neden == b.neden == "ecall" and t.yazmaclar == b.yazmaclar and tek.veri.bayt == boru.veri.bayt \
        and t.komut_sayisi == b.komut_sayisi
    return t, b, ayni


def x(s, ad):
    return s.yazmaclar[YAZMACLAR[ad]]


# ------------------------------------------------------------------ 2. elle hesaplanmış zamanlama
# (ad, program, yönlendirme, komut, bekleme, boşaltma)
ZAMANLAMA = [
    ("çakışma yok", """
        li t0, 1
        li t1, 2
        li t2, 3
        li t3, 4
        ecall""", True, 5, 0, 0),

    ("art arda bağımlılık, YÖNLENDİRME VAR", """
        li  t0, 5
        add t1, t0, t0
        add t2, t1, t1
        ecall""", True, 4, 0, 0),

    ("art arda bağımlılık, yönlendirme yok (her biri 2 bekleme)", """
        li  t0, 5
        add t1, t0, t0
        add t2, t1, t1
        ecall""", False, 4, 4, 0),

    ("load-use: yönlendirmeyle bile 1 bekleme", """
        .data
    v:  .word 7
        .text
        la  s0, v
        lw  t0, 0(s0)
        add t1, t0, t0
        ecall""", True, 5, 1, 0),

    ("load-use, yönlendirme yok (lui→addi→lw→add: 3 × 2 bekleme)", """
        .data
    v:  .word 7
        .text
        la  s0, v
        lw  t0, 0(s0)
        add t1, t0, t0
        ecall""", False, 5, 6, 0),

    ("araya bir komut girince load-use beklemesi kalkar", """
        .data
    v:  .word 7
        .text
        la  s0, v
        lw  t0, 0(s0)
        li  t2, 1
        add t1, t0, t0
        ecall""", True, 6, 0, 0),

    ("1+…+100 döngüsü: 99 alınan dallanma × 2 = 198 boşaltma", """
        li   t0, 100
        li   t1, 0
    d:  add  t1, t1, t0
        addi t0, t0, -1
        bnez t0, d
        ecall""", True, 303, 0, 198),

    ("1+…+100, yönlendirme yok (addi→bnez her turda 2, ilk add 2)", """
        li   t0, 100
        li   t1, 0
    d:  add  t1, t1, t0
        addi t0, t0, -1
        bnez t0, d
        ecall""", False, 303, 202, 198),

    ("jal + ret + j: 3 atlama × 2 = 6 boşaltma", """
        jal  ra, f
        j    son
    f:  li   a0, 42
        ret
    son: ecall""", True, 5, 0, 6),
]
for ad, metin, yon, komut, bek, bos in ZAMANLAMA:
    t, b, ayni = iki_cekirdek(metin, yon)
    beklenen = komut + 4 + bek + bos
    kontrol(f"{ad}: çevrim {b.cevrim} = {komut}+4+{bek}+{bos}, CPI {b.cpi:.2f}",
            ayni and (b.komut_sayisi, b.bekleme, b.bosaltma, b.cevrim) == (komut, bek, bos, beklenen))

# ------------------------------------------------------------------ 3. şema (ders kitabı)
p = cevir(""".data
v:  .word 7
    .text
    li  s0, 0
    lw  t0, 0(s0)
    add t1, t0, t0
    ecall""")
b = BoruHatti(p, tahmin="yok").calistir()
satirlar = {pc: {} for pc in (0, 4, 8, 12)}
for c in b.iz:
    for asama in ("IF", "ID", "EX", "MEM", "WB"):
        if c[asama] in satirlar:
            satirlar[c[asama]][c["cevrim"]] = asama
KITAP = {
    0:  {1: "IF", 2: "ID", 3: "EX", 4: "MEM", 5: "WB"},                     # li s0
    4:  {2: "IF", 3: "ID", 4: "EX", 5: "MEM", 6: "WB"},                     # lw t0
    8:  {3: "IF", 4: "ID", 5: "ID", 6: "EX", 7: "MEM", 8: "WB"},            # add: ID'de 1 çevrim bekler
    12: {4: "IF", 5: "IF", 6: "ID", 7: "EX", 8: "MEM", 9: "WB"},            # ecall: IF'te bekler
}
kontrol("load-use şeması ders kitabıyla aynı (add ID'de, ecall IF'te 1 çevrim bekler)", satirlar == KITAP)
kontrol("bekleme, çakışmanın algılandığı çevrimde (4: add ID'de, lw EX'te) işaretli",
        [c["cevrim"] for c in b.iz if c["olay"] == "bekleme"] == [4])

# ------------------------------------------------------------------ gerçek veri: bir satırlık çarp-topla
from bom_calisma.python_siniflandirici import Donusturucu, Model  # noqa: E402
from bom_calisma.tam_sayi_islemleri import carp_topla  # noqa: E402

cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
i = [c["id"] for c in cag].index("T0059")
x8 = Donusturucu.yukle().vektore_cevir(ham[52 + i])
model = Model.yukle()
w = model.agirlik[model.turler.index("nefes_darligi")]
SATIR = f"""
        .data
    x:  .byte {", ".join(map(str, x8.tolist()))}
    w:  .byte {", ".join(map(str, w.tolist()))}
        .text
        la   s0, x
        la   s1, w
        li   t0, 128
        li   a0, 0
    d:  lb   t1, 0(s0)
        lb   t2, 0(s1)
        mul  t3, t1, t2
        add  a0, a0, t3
        addi s0, s0, 1
        addi s1, s1, 1
        addi t0, t0, -1
        bnez t0, d
        ecall"""
t, b, ayni = iki_cekirdek(SATIR)
kontrol(f"T0059 satırı: boru hattı {x(b, 'a0')} = tek çevrim = Python {carp_topla(w, x8)}",
        ayni and x(b, "a0") == carp_topla(w, x8))
kontrol(f"T0059 satırı: çevrim {b.cevrim} = 1031 + 4 + 128 bekleme (lb→mul) + 254 boşaltma (127 dallanma)",
        (b.bekleme, b.bosaltma, b.cevrim) == (128, 254, 1031 + 4 + 128 + 254))

# Aynı satır, lb'ler arasına bağımsız iş koyarak (komut sırasını değiştirmek = derleyici işi)
SATIR2 = SATIR.replace("""lb   t2, 0(s1)
        mul  t3, t1, t2""", """lb   t2, 0(s1)
        addi s0, s0, 1
        mul  t3, t1, t2""").replace("""add  a0, a0, t3
        addi s0, s0, 1""", "add  a0, a0, t3")
t2_, b2, ayni2 = iki_cekirdek(SATIR2)
kontrol(f"komutları yeniden sıralayınca bekleme 128 → {b2.bekleme}, çevrim {b.cevrim} → {b2.cevrim}, sonuç aynı",
        ayni2 and x(b2, "a0") == x(b, "a0") and b2.bekleme == 0 and b2.cevrim == b.cevrim - 128)

# ------------------------------------------------------------------ 1. rastgele programlar: tek çevrim = boru hattı
YAZ = ["t0", "t1", "t2", "a0", "a1", "a2"]          # az yazmaç → sık çakışma
R = ["add", "sub", "and", "or", "xor", "sll", "srl", "sra", "slt", "sltu", "mul"]
I = ["addi", "andi", "ori", "xori", "slti", "sltiu"]


def rastgele_program(rng):
    satirlar = [".data", "alan: .space 64", ".text", "la s0, alan"]
    n = rng.randint(10, 40)
    for j in range(n):
        satirlar.append(f"k{j}:")
        tur = rng.random()
        rd, r1, r2 = rng.choice(YAZ), rng.choice(YAZ), rng.choice(YAZ)
        if tur < 0.35:
            satirlar.append(f"  {rng.choice(R)} {rd}, {r1}, {r2}")
        elif tur < 0.55:
            satirlar.append(f"  {rng.choice(I)} {rd}, {r1}, {rng.randint(-2048, 2047)}")
        elif tur < 0.62:
            satirlar.append(f"  {rng.choice(['slli', 'srli', 'srai'])} {rd}, {r1}, {rng.randint(0, 31)}")
        elif tur < 0.72:
            satirlar.append(f"  sw {r1}, {4 * rng.randint(0, 15)}(s0)")
        elif tur < 0.82:
            boy = rng.choice([("lw", 4), ("lh", 2), ("lhu", 2), ("lb", 1), ("lbu", 1)])
            satirlar.append(f"  {boy[0]} {rd}, {boy[1] * rng.randint(0, 64 // boy[1] - 1)}(s0)")
        elif tur < 0.95:                                  # yalnızca ileri dallanma: sonsuz döngü olmaz
            hedef = rng.randint(j + 1, n)
            satirlar.append(f"  {rng.choice(['beq', 'bne', 'blt', 'bge', 'bltu', 'bgeu'])} {r1}, {r2}, k{hedef}")
        else:
            satirlar.append(f"  lui {rd}, {rng.randint(0, 0xFFFFF)}")
    satirlar += [f"k{n}:", "  ecall"]
    return "\n".join(satirlar)


rng = random.Random(112)
hepsi_ayni = True
toplam_bek = toplam_bos = 0
for _ in range(150):
    metin = rastgele_program(rng)
    for yon in (True, False):
        t, b, ayni = iki_cekirdek(metin, yon)
        hepsi_ayni &= ayni and b.cevrim == b.komut_sayisi + 4 + b.bekleme + b.bosaltma
        toplam_bek += b.bekleme
        toplam_bos += b.bosaltma
kontrol(f"300 rastgele programda (150 × yönlendirmeli/yönlendirmesiz) sonuçlar tek çevrimle birebir aynı"
        f" ({toplam_bek} bekleme, {toplam_bos} boşaltma denendi)", hepsi_ayni and toplam_bek > 0 and toplam_bos > 0)

# ------------------------------------------------------------------ 4. istisnalar
# jal x0, 8 → arkasındaki geçersiz komut getirilir ama çöpe gider
s = BoruHatti(Program(komutlar=[0x0080006F, 0xFFFFFFFF, 0x00000073], kaynak=[(1, "")] * 3), tahmin="yok").calistir()
kontrol(f"yanlış yoldaki geçersiz komut hata vermedi ({s.neden})", s.neden == "ecall")
s = BoruHatti(Program(komutlar=[0x00000073, 0xFFFFFFFF], kaynak=[(1, "")] * 2), tahmin="yok").calistir()
kontrol(f"ecall'dan sonraki geçersiz komut hata vermedi ({s.neden})", s.neden == "ecall")
s = BoruHatti(Program(komutlar=[0x00000013, 0xFFFFFFFF], kaynak=[(1, "")] * 2), tahmin="yok").calistir()
kontrol(f"doğru yoldaki geçersiz komut hata verdi ({s.neden})", "geçersiz komut" in s.neden)
s = BoruHatti(cevir("li t0, 2\nlw a0, 0(t0)\necall"), tahmin="yok").calistir()
kontrol(f"hizasız erişim boru hattında da yakalanıyor ({s.neden})", "hizasız" in s.neden)
s = BoruHatti(cevir("addi t0, t0, 1"), tahmin="yok").calistir()
kontrol(f"ecall'sız program dışına çıkış yakalanıyor ({s.neden})", "program dışına" in s.neden)
