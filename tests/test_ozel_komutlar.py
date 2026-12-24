"""Adım 9 testleri: hibrit (dot4) ve CISC (vdotm), üç mimarinin karşılaştırması (T10).

Çalıştırma (proje klasöründe):  uv run python tests/test_ozel_komutlar.py

Kanıtlar:
  1. Kodlama: dot4 ve vdotm, custom-0 alanında (0001011) beklenen bitlerle kodlanıyor.
  2. dot4 ALU işlemi: 4 işaretli baytın çarp-toplamı (sınır değerleri dahil).
  3. vdotm: doğru toplam, doğru maliyet (sabit 3 + 3n, yazmaç 4 + 3n), boru hattında çakışmalar doğru.
  4. Tek çevrim = boru hattı (rastgele programlar, dot4 ve vdotm dahil).
  5. Sınıflandırma: üç mimari, 25 doğrulama çağrısında 18 skor Python ile birebir; hız karşılaştırması.
  6. Paketleme dot4 olmadan işe yarar mı? (lw + açma ile lb)
  7. Hatırlatma (Adım 8): yeni programlar üç tahminciyle ölçülür.
"""

import copy
import json
import random
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import YAZMACLAR, cevir  # noqa: E402
from bom_calisma.python_siniflandirici import Donusturucu, Model, siniflandir  # noqa: E402
from bom_calisma.tam_sayi_islemleri import carp_topla  # noqa: E402
from bom_calisma.simulator import BoruHatti, Cekirdek, ayarlar_yukle  # noqa: E402
from bom_calisma.simulator.tek_cevrimli_islemci import dot4  # noqa: E402
from bom_calisma.simulator.siniflandirma import SimulatorSiniflandirici  # noqa: E402

AY = ayarlar_yukle()
AY_YAZMAC = copy.deepcopy(AY)
AY_YAZMAC["cisc"]["vdotm_uzunluk"] = "yazmac"


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


def iki(metin, ay=AY, tahmin=None):
    p = cevir(metin)
    t = Cekirdek(p, ay).calistir()
    b = BoruHatti(p, ay, tahmin=tahmin).calistir()
    ayni = t.neden == b.neden == "ecall" and t.yazmaclar == b.yazmaclar and t.komut_sayisi == b.komut_sayisi \
        and b.cevrim == b.komut_sayisi + 4 + b.bekleme + b.bosaltma + b.ek_cevrim
    return t, b, ayni


def x(s, ad):
    return s.yazmaclar[YAZMACLAR[ad]]


def paket(*b):                      # 4 işaretli bayt → 32-bit kelime (bayt 0 en sağda)
    return sum((v & 0xFF) << (8 * i) for i, v in enumerate(b)) - (1 << 32 if b[3] < 0 else 0)


# ------------------------------------------------------------------ 1. kodlama
kontrol("dot4 t3, t1, t2 → 0x00730e0b (custom-0, funct3 000)", cevir(".text\ndot4 t3, t1, t2").komutlar == [0x00730E0B])
kontrol("vdotm a0, t0, s0 → 0x0082950b (custom-0, funct3 001)", cevir(".text\nvdotm a0, t0, s0").komutlar == [0x0082950B])

# ------------------------------------------------------------------ 2. dot4 ALU
kontrol("dot4 [−18,42,17,20]·[−27,53,19,85] = 486+2226+323+1700 = 4735",
        dot4(paket(-18, 42, 17, 20), paket(-27, 53, 19, 85)) == 4735)
kontrol("dot4 sınırlar: 4 × (−127·−127) = 64516, 4 × (−128·127) = −65024, 0 = 0",
        dot4(paket(-127, -127, -127, -127), paket(-127, -127, -127, -127)) == 64516
        and dot4(paket(-128, -128, -128, -128), paket(127, 127, 127, 127)) == -65024 and dot4(0, 0) == 0)
rng = random.Random(9)
ok = True
for _ in range(500):
    a, b = [rng.randint(-128, 127) for _ in range(4)], [rng.randint(-128, 127) for _ in range(4)]
    ok &= dot4(paket(*a), paket(*b)) == sum(p * q for p, q in zip(a, b))
kontrol("dot4: 500 rastgele paket, Python toplamıyla aynı", ok)

# ------------------------------------------------------------------ 3. vdotm
VEKTOR = """
        .data
    v1: .byte 1, -2, 3, -4, 5, 6, 7, 8
    v2: .byte 10, 20, -30, 40, 50, 1, 1, 1
        .text
        la   t0, v1
        la   s0, v2
        li   a0, 5
        vdotm a0, t0, s0
        ecall"""
beklenen5 = 1 * 10 + (-2) * 20 + 3 * (-30) + (-4) * 40 + 5 * 50
t, b, ayni = iki(VEKTOR, AY_YAZMAC)
kontrol(f"vdotm yazmaç kipi: uzunluk a0'dan (5) → {x(b, 'a0')} = {beklenen5}; maliyet 4+3·5 = 19 → ek {b.ek_cevrim}",
        ayni and x(b, "a0") == beklenen5 and b.ek_cevrim == 18 and t.cevrim == t.komut_sayisi + 18)
kucuk = copy.deepcopy(AY)
kucuk["cisc"]["sabit_uzunluk"] = 8
t, b, ayni = iki(VEKTOR, kucuk)
beklenen8 = beklenen5 + 6 + 7 + 8
kontrol(f"vdotm sabit kip (8): a0'daki 5 yok sayılır → {x(b, 'a0')} = {beklenen8}; maliyet 3+3·8 = 27 → ek {b.ek_cevrim}",
        ayni and x(b, "a0") == beklenen8 and b.ek_cevrim == 26)

YUKLE_KULLAN = """
        .data
    v1: .byte 3, 4, 0, 0
    v2: .byte 5, 6, 0, 0
    n:  .word 2
    p:  .word 4
        .text
        la   t1, n
        lw   a0, 0(t1)          # uzunluk bellekten, hemen ardından vdotm (load-use)
        li   t0, 0
        lw   s0, 4(t1)          # adres bellekten, hemen ardından vdotm (load-use)
        vdotm a0, t0, s0
        addi a1, a0, 1          # vdotm'nin sonucunu hemen kullan (yönlendirme)
        ecall"""
t, b, ayni = iki(YUKLE_KULLAN, AY_YAZMAC)
kontrol(f"vdotm çakışmaları: lw → vdotm beklemesi ({b.bekleme}), sonuç hemen kullanılıyor (a1 = {x(b, 'a1')} = 3·5+4·6+1)",
        ayni and x(b, "a1") == 40 and b.bekleme == 1)
for yon in (False,):
    p = cevir(YUKLE_KULLAN)
    bb = BoruHatti(p, AY_YAZMAC, yonlendirme=yon).calistir()
    kontrol(f"vdotm yönlendirme kapalıyken de doğru (a1 = {x(bb, 'a1')}, bekleme {bb.bekleme})",
            x(bb, "a1") == 40 and bb.yazmaclar == t.yazmaclar)

# ------------------------------------------------------------------ 4. rastgele programlar (dot4 + vdotm dahil)
YAZ = ["t0", "t1", "t2", "a0", "a1", "a2"]


def rastgele(rng):
    s = [".data", "alan: .space 64", ".text", "la s0, alan", "li s1, 2"]
    n = rng.randint(10, 25)
    s.append("dis:")
    for j in range(n):
        s.append(f"k{j}:")
        tur, rd, r1, r2 = rng.random(), rng.choice(YAZ), rng.choice(YAZ), rng.choice(YAZ)
        if tur < 0.3:
            s.append(f"  {rng.choice(['add', 'sub', 'xor', 'mul', 'dot4', 'dot4'])} {rd}, {r1}, {r2}")
        elif tur < 0.45:
            s.append(f"  addi {rd}, {r1}, {rng.randint(-100, 100)}")
        elif tur < 0.55:
            s.append(f"  sw {r1}, {4 * rng.randint(0, 15)}(s0)")
        elif tur < 0.65:
            s.append(f"  lw {rd}, {4 * rng.randint(0, 15)}(s0)")
        elif tur < 0.75:                                   # vdotm: güvenli adreslerle
            s += [f"  addi a3, s0, {rng.randint(0, 32)}", f"  addi a4, s0, {rng.randint(0, 32)}",
                  f"  li {rd}, {rng.randint(0, 16)}", f"  vdotm {rd}, a3, a4"]
        else:
            s.append(f"  {rng.choice(['beq', 'bne', 'blt', 'bge'])} {r1}, {r2}, k{rng.randint(j + 1, n)}")
    s += [f"k{n}:", "  addi s1, s1, -1", "  bnez s1, dis", "  ecall"]
    return "\n".join(s)


rng = random.Random(10)
hepsi, n_dot, n_vd = True, 0, 0
for _ in range(80):
    m = rastgele(rng)
    for ay in (AY, AY_YAZMAC):
        for tahmin in ("yok", "2bit"):
            t, b, ayni = iki(m, ay, tahmin)
            hepsi &= ayni
            n_dot += b.dagilim["dot4"]
            n_vd += b.dagilim["vdotm"]
kontrol(f"80 rastgele program × 2 kip × 2 tahmin: tek çevrim = boru hattı ({n_dot} dot4, {n_vd} vdotm çalıştı)",
        hepsi and n_dot > 0 and n_vd > 0)

# ------------------------------------------------------------------ 5. sınıflandırma: üç mimari
model, d = Model.yukle(), Donusturucu.yukle()
sim = SimulatorSiniflandirici(model)
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
DOG = [(c, d.vektore_cevir(ham[52 + j])) for j, c in enumerate(cag) if c["bolum"] == "dogrulama"][:25]

ozet = {}
for mim in ("risc", "hibrit", "cisc"):
    ayni = 0
    S = []
    for c, xv in DOG:
        s = sim.siniflandir(xv, mimari=mim)
        r = siniflandir(model, xv)
        ayni += s["skorlar"] == r["skorlar"] and s["olay_turu"] == r["olay_turu"] and s["anlam_puani"] == r["anlam_puani"]
        S.append(s)
    ozet[mim] = {k: float(np.mean([s[k] for s in S])) for k in ("komut", "cevrim", "bekleme", "bosaltma", "ek_cevrim")}
    kontrol(f"{mim:<6}: 18 skor + tür + puan Python ile aynı ({ayni}/{len(DOG)}); bekleme {ozet[mim]['bekleme']:.0f}",
            ayni == len(DOG) and ozet[mim]["bekleme"] == 0)
for c, xv in DOG[:3]:
    tk = sim.siniflandir(xv, cekirdek="tek", mimari="hibrit")
    kontrol(f"{c['id']}: hibrit tek çevrimli çekirdekte de aynı skorlar ({tk['cevrim']} çevrim)",
            tk["skorlar"] == siniflandir(model, xv)["skorlar"])

print("\n       mimari   komut     çevrim    CPI    boşaltma  çok-çevrim   RISC'e göre")
for mim, o in ozet.items():
    print(f"       {mim:<7} {o['komut']:7,.0f}  {o['cevrim']:9,.0f}  {o['cevrim'] / o['komut']:5.2f}  {o['bosaltma']:8,.0f}  "
          f"{o['ek_cevrim']:10,.0f}   ×{ozet['risc']['cevrim'] / o['cevrim']:.2f}")
print()
hizlanma = ozet["risc"]["cevrim"] / ozet["hibrit"]["cevrim"]
kontrol(f"hedef: hibrit RISC'ten en az 3 kat hızlı (×{hizlanma:.2f}) ve ≤ 10.000 çevrim ({ozet['hibrit']['cevrim']:,.0f})",
        hizlanma >= 3 and ozet["hibrit"]["cevrim"] <= 10000)
kontrol(f"sıralama: hibrit < CISC < RISC ({ozet['hibrit']['cevrim']:,.0f} < {ozet['cisc']['cevrim']:,.0f} < {ozet['risc']['cevrim']:,.0f})",
        ozet["hibrit"]["cevrim"] < ozet["cisc"]["cevrim"] < ozet["risc"]["cevrim"])

# CISC: sabit ve yazmaç kipi
fark = [sim.siniflandir(xv, mimari="cisc", ayarlar=AY_YAZMAC)["cevrim"] - sim.siniflandir(xv, mimari="cisc")["cevrim"]
        for _, xv in DOG[:5]]
ayni_k = all(sim.siniflandir(xv, mimari="cisc", ayarlar=AY_YAZMAC)["skorlar"] == siniflandir(model, xv)["skorlar"]
             for _, xv in DOG[:5])
kontrol(f"CISC yazmaç kipi aynı skorları veriyor; sabite göre fark çağrı başına {fark[0]} çevrim "
        f"(18 satır × 1 okuma; %{100 * fark[0] / ozet['cisc']['cevrim']:.2f})", ayni_k and fark == [18] * 5)

# ------------------------------------------------------------------ 6. paketleme dot4'süz işe yarar mı?
x8 = DOG[0][1]
w = model.agirlik[0]
VERI = f""".data
x:  .byte {", ".join(map(str, x8.tolist()))}
w:  .byte {", ".join(map(str, w.tolist()))}
.text
    la t0, x
    la s0, w
    addi t5, s0, 128
    li a0, 0
"""
LB = VERI + """d:
    lb t1, 0(t0)
    lb t2, 0(s0)
    addi t0, t0, 1
    addi s0, s0, 1
    mul t3, t1, t2
    add a0, a0, t3
    bne s0, t5, d
    ecall"""
ACMA = "\n".join(f"    slli a1, t1, {24 - 8 * i}\n    srai a1, a1, 24\n    slli a2, t2, {24 - 8 * i}\n    srai a2, a2, 24\n"
                 f"    mul t3, a1, a2\n    add a0, a0, t3" for i in range(3))
LW = VERI + f"""d:
    lw t1, 0(t0)
    lw t2, 0(s0)
    addi t0, t0, 4
    addi s0, s0, 4
{ACMA}
    srai a1, t1, 24
    srai a2, t2, 24
    mul t3, a1, a2
    add a0, a0, t3
    bne s0, t5, d
    ecall"""
DOT4 = VERI + """d:
    lw t1, 0(t0)
    lw t2, 0(s0)
    addi t0, t0, 4
    addi s0, s0, 4
    dot4 t3, t1, t2
    add a0, a0, t3
    bne s0, t5, d
    ecall"""
dogru = carp_topla(w, x8)
sonuc = {}
for ad, prog in (("lb (bugün)", LB), ("lw + kaydırarak açma", LW), ("lw + dot4", DOT4)):
    t, b, ayni = iki(prog)
    sonuc[ad] = b
    kontrol(f"bir satır, {ad:<20}: toplam {x(b, 'a0')} = {dogru}, komut {b.komut_sayisi}, çevrim {b.cevrim}",
            ayni and x(b, "a0") == dogru)
kontrol("bulgu: paketleme tek başına neredeyse kazandırmıyor; kazanç dot4 ile geliyor",
        abs(sonuc["lw + kaydırarak açma"].cevrim - sonuc["lb (bugün)"].cevrim) / sonuc["lb (bugün)"].cevrim < 0.1
        and sonuc["lw + dot4"].cevrim * 3 < sonuc["lb (bugün)"].cevrim)

# ------------------------------------------------------------------ 7. hatırlatma: tahminciler (Adım 8)
print()
satir = []
for mim in ("hibrit", "cisc"):
    c = {t_: float(np.mean([sim.siniflandir(xv, mimari=mim, tahmin=t_)["cevrim"] for _, xv in DOG[:10]]))
         for t_ in ("yok", "2bit", "perceptron")}
    satir.append((mim, c))
    print(f"       {mim:<7} tahmin yok {c['yok']:7,.0f}   2-bit {c['2bit']:7,.0f}   perceptron {c['perceptron']:7,.0f}")
perceptron_one = any(c["perceptron"] < c["2bit"] for _, c in satir)
kontrol("🔔 hatırlatma (Adım 8): perceptron yeni programlarda 2-bit'i geçiyor mu? → "
        + ("EVET, varsayılanı değiştirmeyi düşün" if perceptron_one else "hayır, varsayılan 2-bit kalabilir"), True)
