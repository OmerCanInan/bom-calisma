"""Adım 5 testleri: tek çevrimli işlemci (T1).

Çalıştırma (proje klasöründe):  uv run python tests/test_tek_cevrimli_islemci.py

Üç tür kanıt:
  1. Her komut grubu için küçük program, sonuçlar elle hesaplanmış.
  2. Aynı programlar RARS'ta da çalıştırılır, yazmaçlar birebir karşılaştırılır.
     (Java ya da araclar/rars1_6.jar yoksa bu kısım ATLANIR.)
  3. İstisnalar: hizasız erişim, bellek dışı, programın sonundan taşma, sonsuz döngü, geçersiz komut.
Ayrıca: gerçek bir çağrının (T0059) bir satırlık çarp-toplamı simülatörde = Python hesabı.
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import YAZMACLAR, Program, cevir  # noqa: E402
from bom_calisma.simulator import KONTROL, Cekirdek, ayarlar_yukle  # noqa: E402

RARS = KOK / "araclar" / "rars1_6.jar"


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


def calistir(metin, ayarlar=None):
    return Cekirdek(cevir(metin), ayarlar).calistir()


def x(sonuc, ad):
    return sonuc.yazmaclar[YAZMACLAR[ad]]


# ------------------------------------------------------------------ kontrol birimi (ders kitabı tablosu)
KITAP = {   # Patterson & Hennessy, ana kontrol birimi: RegWrite, ALUSrc, MemRead, MemWrite, MemtoReg, Branch
    0b0110011: (1, 0, 0, 0, "alu", 0),      # R
    0b0000011: (1, 1, 1, 0, "bellek", 0),   # lw
    0b0100011: (0, 1, 0, 1, None, 0),       # sw
    0b1100011: (0, 0, 0, 0, None, 1),       # beq
}
kontrol("kontrol sinyalleri ders kitabı tablosuyla aynı (R, lw, sw, beq)",
        all((KONTROL[op]["yaz"], KONTROL[op]["b_imm"], KONTROL[op]["oku"], KONTROL[op]["yazb"],
             KONTROL[op]["kaynak"], KONTROL[op]["dal"]) == v for op, v in KITAP.items()))

# ------------------------------------------------------------------ 1. elle hesaplanmış programlar
# (ad, program, beklenen yazmaçlar, RARS'ta karşılaştırılmayacak yazmaçlar)
# RARS'ta komutlar 0x3000'den başlar; bu yüzden pc'ye bağlı değerler (ra, auipc) yalnızca elle kontrol edilir.
PROGRAMLAR = [
    ("aritmetik", """
        li t0, 7
        li t1, -3
        add a0, t0, t1
        sub a1, t0, t1
        mul a2, t0, t1
        and a3, t0, t1
        or  a4, t0, t1
        xor a5, t0, t1
        ecall""", dict(a0=4, a1=10, a2=-21, a3=5, a4=-1, a5=-6), []),

    ("32-bit taşma", """
        li  t0, 0x7FFFFFFF
        addi a0, t0, 1
        li  t1, 0x10000
        mul a1, t1, t1
        li  t2, 65537
        mul a2, t2, t2
        ecall""", dict(a0=-2**31, a1=0, a2=131073), []),        # 65537² = 2³² + 131073

    ("kaydırma (mantıksal / aritmetik)", """
        li   t0, -16
        srai a0, t0, 2
        srli a1, t0, 28
        slli a2, t0, 4
        li   t1, 33
        sll  a3, t0, t1
        sra  a4, t0, t1
        srl  a5, t0, t1
        ecall""", dict(a0=-4, a1=15, a2=-256, a3=-32, a4=-8, a5=2147483640), []),   # 33 & 31 = 1

    ("karşılaştırma (işaretli / işaretsiz)", """
        li    t0, -1
        li    t1, 1
        slt   a0, t0, t1
        sltu  a1, t0, t1
        slti  a2, t0, 0
        sltiu a3, t1, -1
        ecall""", dict(a0=1, a1=0, a2=1, a3=1), []),             # işaretsiz bakınca −1 = 4.294.967.295

    ("bellek (bayt, yarım, kelime; little-endian)", """
        .data
        v: .word 0
        .text
        la  s0, v
        li  t0, -2
        sw  t0, 0(s0)
        lw  a0, 0(s0)
        lb  a1, 0(s0)
        lbu a2, 0(s0)
        lh  a3, 0(s0)
        lhu a4, 0(s0)
        li  t1, 0x1234
        sh  t1, 2(s0)
        lw  a5, 0(s0)
        sb  t1, 1(s0)
        lw  a6, 0(s0)
        ecall""", dict(a0=-2, a1=-2, a2=254, a3=-2, a4=65534, a5=0x1234FFFE, a6=0x123434FE), []),

    ("x0 hep sıfır", """
        addi x0, x0, 5
        add  a0, x0, x0
        ecall""", dict(a0=0, zero=0), []),

    ("dallanmalar (alınan / alınmayan)", """
        li  t0, 3
        li  t1, 5
        li  a0, 0
        blt t0, t1, L1
        addi a0, a0, 1
    L1: bge t0, t1, L2
        addi a0, a0, 2
    L2: bltu t1, t0, L3
        addi a0, a0, 4
    L3: beq t0, t0, L4
        addi a0, a0, 8
    L4: bne t0, t0, L5
        addi a0, a0, 16
    L5: ecall""", dict(a0=2 + 4 + 16), []),             # alınan dallanmalar 1 ve 8'i atlar

    ("atlama ve dönüş (jal / ret)", """
        jal  ra, f
        addi a1, a1, 1
        j    son
    f:  li   a0, 42
        ret
    son: ecall""", dict(a0=42, a1=1, ra=4), ["ra"]),

    ("lui / auipc", """
        lui   a0, 0x12345
        addi  a0, a0, 0x678
        auipc a1, 1
        ecall""", dict(a0=0x12345678, a1=4096 + 8), ["a1"]),
]

for ad, metin, beklenen, _ in PROGRAMLAR:
    s = calistir(metin)
    gelen = {r: x(s, r) for r in beklenen}
    kontrol(f"{ad}: {gelen}", s.neden == "ecall" and gelen == beklenen)

# ------------------------------------------------------------------ döngü: çevrim sayısı ve CPI
s = calistir("""
        li   t0, 100
        li   t1, 0
    d:  add  t1, t1, t0
        addi t0, t0, -1
        bnez t0, d
        ecall""")
kontrol(f"1+2+…+100 = {x(s, 't1')}, çevrim {s.cevrim} (2 + 3×100 + 1 = 303), CPI {s.cpi:.0f}",
        x(s, "t1") == 5050 and s.cevrim == 303 and s.cpi == 1)

# ------------------------------------------------------------------ gerçek veri: bir satırlık çarp-topla (Adım 7'nin ön denemesi)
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
s = calistir(SATIR)
beklenen = carp_topla(w, x8)
kontrol(f"T0059 · nefes_darligi satırı: simülatör {x(s, 'a0')} = Python {beklenen}", x(s, "a0") == beklenen)
kontrol(f"çevrim {s.cevrim} = 6 hazırlık + 8×128 döngü + 1 ecall = 1031", s.cevrim == 1031)
PROGRAMLAR.append(("T0059 satırı", SATIR, {"a0": beklenen}, []))

# ------------------------------------------------------------------ 2. RARS ile karşılaştırma
KARSILASTIR = [f"x{i}" for i in range(4, 32)]            # sp (x2) ve gp (x3) RARS'ta sıfırdan başlamaz
java = shutil.which("java")
if java is None or not RARS.exists():
    print("ATLANDI RARS karşılaştırması (java ya da araclar/rars1_6.jar yok)")
else:
    with tempfile.TemporaryDirectory() as d:
        for ad, metin, _, haric in PROGRAMLAR:
            dosya = Path(d) / "p.asm"
            dosya.write_text(re.sub(r"^\s*(\w+:\s*)?ecall\s*$", r"\1nop", metin, flags=re.M), encoding="utf-8")
            cikti = subprocess.run([java, "-jar", str(RARS), "nc", "mc", "CompactDataAtZero", "dec",
                                    *KARSILASTIR, str(dosya)], capture_output=True, text=True, timeout=120).stdout
            rars = {m.group(1): int(m.group(2)) for m in re.finditer(r"^(x\d+)\t(-?\d+)$", cikti, re.M)}
            biz = calistir(metin)
            haric_no = {f"x{YAZMACLAR[r]}" for r in haric}
            fark = [r for r in KARSILASTIR if r not in haric_no and rars.get(r) != biz.yazmaclar[int(r[1:])]]
            kontrol(f"RARS ile aynı yazmaçlar: {ad}" + (f"  farklı: {fark}" if fark else ""),
                    len(rars) == len(KARSILASTIR) and not fark)

# ------------------------------------------------------------------ 3. istisnalar
ISTISNALAR = [
    ("hizasız kelime okuma", "li t0, 2\nlw a0, 0(t0)\necall", "hizasız 4 baytlık"),
    ("veri belleği dışı", "li t0, 70000\nlw a0, 0(t0)\necall", "veri belleği dışı"),
    ("ecall olmadan program bitti", "addi t0, t0, 1", "program dışına"),
]
for ad, metin, parca in ISTISNALAR:
    s = calistir(metin)
    kontrol(f"istisna: {ad} → '{s.neden}'", parca in s.neden)

kucuk = ayarlar_yukle()
kucuk["en_fazla_cevrim"] = 1000
s = calistir("d: j d", kucuk)
kontrol(f"istisna: sonsuz döngü 1000 çevrimde durduruldu → '{s.neden}'", "çevrim sınırı" in s.neden and s.cevrim == 1000)
s = Cekirdek(Program(komutlar=[0xFFFFFFFF], kaynak=[(1, "?")])).calistir()
kontrol(f"istisna: geçersiz komut → '{s.neden}'", "geçersiz komut" in s.neden)
