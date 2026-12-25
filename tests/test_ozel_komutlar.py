"""Özel komutların testleri: dot4 ve noron (satır nöronu). Belge: 3.6.2, 3.7, 3.9.2, 3.11.

Çalıştırma (proje klasöründe):  uv run python tests/test_ozel_komutlar.py

Kanıtlar:
  1. Kodlama: iki komut da elle çevrilmiş makine koduyla aynı.
  2. dot4: elle çözülmüş örnek, en uç sayılar, rastgele paketler.
  3. noron: elle çözülmüş örnek, en uç sayılar, rastgele satırlar, 36 çevrimlik iç akış.
  4. noron hataları: hizasız adres, sınır dışı adres, atlanmış ağırlık kopyası.
  5. Boru hattı: öndeki sw, arkadaki add, yönlendirme kapalı.
  6. Rastgele programlar: tek çevrimli işlemci = boru hattı (dot4 ve noron dahil).
"""

import random
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import YAZMACLAR, cevir  # noqa: E402
from bom_calisma.simulator import BoruHatti, Cekirdek, ayarlar_yukle  # noqa: E402
from bom_calisma.simulator.bellek import VeriBellegi  # noqa: E402
from bom_calisma.simulator.satir_noronu import AgirlikBellegi, SatirNoronu  # noqa: E402
from bom_calisma.simulator.tek_cevrimli_islemci import dot4  # noqa: E402

AY = ayarlar_yukle()


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


# Programı iki işlemcide de çalıştırır. Her birinin ağırlık belleği ayrıdır (biri ötekini etkilemesin).
def iki(metin, tahmin=None, yonlendirme=None):
    p = cevir(metin)
    tek, boru = Cekirdek(p, AY), BoruHatti(p, AY, tahmin=tahmin, yonlendirme=yonlendirme)
    t, b = tek.calistir(), boru.calistir()
    ayni = (t.neden == b.neden == "ecall" and t.yazmaclar == b.yazmaclar and t.komut_sayisi == b.komut_sayisi
            and tek.veri.bayt == boru.veri.bayt and tek.agirlik.bayt == boru.agirlik.bayt
            and (t.bellek_okuma, t.bellek_yazma, t.agirlik_okuma) == (b.bellek_okuma, b.bellek_yazma, b.agirlik_okuma)
            and b.cevrim == b.komut_sayisi + 4 + b.bekleme + b.bosaltma + b.ek_cevrim)
    return t, b, ayni


def x(s, ad):
    return s.yazmaclar[YAZMACLAR[ad]]


def paket(*b):                      # 4 işaretli bayt → 32-bit kelime (bayt 0 en sağda)
    return sum((v & 0xFF) << (8 * i) for i, v in enumerate(b)) - (1 << 32 if b[3] < 0 else 0)


# ------------------------------------------------------------------ 1. kodlama (belge 3.9.2)
kontrol("dot4 t3, t1, t2 → 0x00730E0B", cevir("dot4 t3, t1, t2").komutlar == [0x00730E0B])
kontrol("noron a0, t0, s0 → 0x0082B50B", cevir("noron a0, t0, s0").komutlar == [0x0082B50B])

# ------------------------------------------------------------------ 2. dot4
kontrol("dot4 [10,−5,20,0]·[12,3,15,−4] = 405 (belge 3.6.3)", dot4(paket(10, -5, 20, 0), paket(12, 3, 15, -4)) == 405)
kontrol("dot4 en uç sayılar: 4 × (127·127) = 64516, 4 × (−127·127) = −64516",
        dot4(paket(127, 127, 127, 127), paket(127, 127, 127, 127)) == 64516
        and dot4(paket(-127, -127, -127, -127), paket(127, 127, 127, 127)) == -64516)
rng = random.Random(9)
ok = True
for _ in range(500):
    a, b = [rng.randint(-128, 127) for _ in range(4)], [rng.randint(-128, 127) for _ in range(4)]
    ok &= dot4(paket(*a), paket(*b)) == sum(p * q for p, q in zip(a, b))
kontrol("dot4: 500 rastgele paket Python toplamıyla aynı", ok)


# ------------------------------------------------------------------ 3. noron, tek başına
# Vektörü veri belleğine (0), ağırlıkları ağırlık belleğine (256) koyar; birimi bitene kadar ilerletir.
def noron_calistir(vektor, agirlik, uzunluk=128):
    veri, ab = VeriBellegi(1024), AgirlikBellegi(4096)
    for i, (v, w) in enumerate(zip(vektor, agirlik)):
        veri.yaz(i, 1, v)
        ab.yansit(256 + i, 1, w)
    n = SatirNoronu(veri, ab, uzunluk)
    n.basla(0, 256)
    cevrim, iz = 1, []
    while not n.bitti:
        n.ilerle()
        cevrim += 1
        iz.append((cevrim, n.okunan is not None, n.carpim is not None, n.toplam))
    return n.toplam, cevrim, iz


t, c, iz = noron_calistir([10, -5, 20, 0, 3, 0, -2, 1], [12, 3, 15, -4, 5, 7, -4, 2], uzunluk=8)
kontrol(f"noron elle çözülmüş örnek (2 paket): 405 + 25 = {t} (belge 3.7.6)", t == 430)
kontrol(f"noron 2 paketle {c} çevrim: 1 başlangıç + 2 paket + 2 kademe + 1 bitiş", c == 6)

VEKTOR = [rng.randint(-127, 127) for _ in range(128)]
AGIRLIK = [rng.randint(-127, 127) for _ in range(128)]
t, c, iz = noron_calistir(VEKTOR, AGIRLIK)
kontrol(f"noron 128 sayı: {t} = Python toplamı, {c} çevrim (belge 3.7.3: 36)",
        t == sum(a * b for a, b in zip(VEKTOR, AGIRLIK)) and c == 36)
okuma = [i for i, o, _, _ in iz if o]
carpma = [i for i, _, m, _ in iz if m]
kontrol(f"iç akış: okuma {okuma[0]}-{okuma[-1]}, çarpma {carpma[0]}-{carpma[-1]}, toplam 35. çevrimde tamam",
        okuma == list(range(2, 34)) and carpma == list(range(3, 35)) and iz[33][3] == t and iz[32][3] != t)
for v, w, beklenen in ((127, 127, 2064512), (-127, 127, -2064512), (-127, -127, 2064512), (0, 127, 0)):
    kontrol(f"noron en uç: 128 × ({v} × {w}) = {beklenen}", noron_calistir([v] * 128, [w] * 128)[0] == beklenen)

# ------------------------------------------------------------------ programla: kopyala, sonra hesapla
satir = lambda ad, d: f"{ad}: .byte " + ", ".join(map(str, d))  # noqa: E731
VERI = f""".data
{satir("v", VEKTOR)}
{satir("w", AGIRLIK)}
.text
"""
KOPYALA = """
        la   t0, w
        addi t1, t0, 128
    k:  lw   t2, 0(t0)
        addi t0, t0, 4
        sw   t2, -4(t0)
        bne  t0, t1, k
"""
HESAPLA = """
        la   s0, w
        li   t0, 0
        noron a0, t0, s0
        addi a1, a0, 10
        ecall
"""
dogru = sum(a * b for a, b in zip(VEKTOR, AGIRLIK))
t, b, ayni = iki(VERI + KOPYALA + HESAPLA)
kontrol(f"kopyala + noron + hemen arkada addi: a0 = {x(b, 'a0')}, a1 = {x(b, 'a1')}, ek çevrim {b.ek_cevrim}, bekleme {b.bekleme}",
        ayni and x(b, "a0") == dogru and x(b, "a1") == dogru + 10 and b.ek_cevrim == 35 and b.bekleme == 0)
kontrol(f"bellek erişimi: veri belleği {b.bellek_okuma} okuma (32 lw + 32 paket), {b.bellek_yazma} yazma; ağırlık belleği {b.agirlik_okuma}",
        (b.bellek_okuma, b.bellek_yazma, b.agirlik_okuma) == (64, 32, 32))
t, b, ayni = iki(VERI + KOPYALA + HESAPLA, yonlendirme=False)
kontrol("yönlendirme kapalıyken de aynı sonuç", ayni and x(b, "a1") == dogru + 10)

# ------------------------------------------------------------------ 4. hatalar
t, b, ayni = iki(VERI + HESAPLA)
kontrol(f"kopya atlanırsa sonuç yanlış çıkar ve yakalanır ({x(b, 'a0')} ≠ {dogru})", ayni and x(b, "a0") == 0 != dogru)
for ad, hazirlik, aranan in (("hizasız vektör adresi", "li t0, 2\nli s0, 256", "katı"),
                             ("hizasız ağırlık adresi", "li t0, 0\nli s0, 258", "katı"),
                             ("ağırlık belleğinin dışı", "li t0, 0\nli s0, 4000", "ağırlık belleği dışı"),
                             ("veri belleğinin dışı", "li t0, 65500\nli s0, 256", "veri belleği dışı"),
                             ("eksi adres", "li t0, -128\nli s0, 256", "veri belleği dışı")):
    p = cevir(hazirlik + "\nnoron a0, t0, s0\necall")
    n1, n2 = Cekirdek(p, AY).calistir().neden, BoruHatti(p, AY).calistir().neden
    kontrol(f"{ad} → iki işlemci de duruyor ({n2})", aranan in n1 and n1 == n2)

# ------------------------------------------------------------------ 5. boru hattı çakışmaları
t, b, ayni = iki(VERI + KOPYALA + """
        la   s0, w
        li   t3, 0x01010101
        sw   t3, 0(x0)           # vektörün ilk paketi noron'dan hemen önce değişiyor
        noron a0, x0, s0
        noron a1, x0, s0         # arka arkaya iki noron
        add  a2, a0, a1
        ecall""")
yeni = dogru + sum((1 - VEKTOR[i]) * AGIRLIK[i] for i in range(4))
kontrol(f"hemen öndeki sw görülüyor, arka arkaya iki noron doğru (a2 = {x(b, 'a2')} = 2 × {yeni})",
        ayni and x(b, "a2") == 2 * yeni and b.ek_cevrim == 70)
t, b, ayni = iki(VERI + KOPYALA + """
        .data
    adres: .word 128
        .text
        la   t1, adres
        lw   s0, 0(t1)           # ağırlık adresi bellekten: noron 1 çevrim bekler
        noron a0, x0, s0
        ecall""")
kontrol(f"lw → noron: 1 bekleme (gelen {b.bekleme}), sonuç doğru", ayni and b.bekleme == 1 and x(b, "a0") == dogru)

# ------------------------------------------------------------------ 6. rastgele programlar
YAZ = ["t0", "t1", "t2", "a0", "a1", "a2"]


def rastgele(rng):
    s = [".data", "alan: .space 512", ".text", "la s0, alan", "li s1, 2"]
    n = rng.randint(10, 25)
    s.append("dis:")
    for j in range(n):
        s.append(f"k{j}:")
        tur, rd, r1, r2 = rng.random(), rng.choice(YAZ), rng.choice(YAZ), rng.choice(YAZ)
        if tur < 0.3:
            s.append(f"  {rng.choice(['add', 'sub', 'xor', 'mul', 'dot4', 'dot4'])} {rd}, {r1}, {r2}")
        elif tur < 0.45:
            s.append(f"  addi {rd}, {r1}, {rng.randint(-100, 100)}")
        elif tur < 0.58:
            ad, boy = rng.choice([("sw", 4), ("sh", 2), ("sb", 1)])       # her boy ağırlık belleğine yansımalı
            s.append(f"  {ad} {r1}, {rng.randrange(0, 384, boy)}(s0)")
        elif tur < 0.65:
            s.append(f"  lw {rd}, {4 * rng.randint(0, 95)}(s0)")
        elif tur < 0.78:
            s += [f"  addi a3, s0, {4 * rng.randint(0, 64)}", f"  addi a4, s0, {4 * rng.randint(0, 64)}",
                  f"  noron {rd}, a3, a4"]
        else:
            s.append(f"  {rng.choice(['beq', 'bne', 'blt', 'bge'])} {r1}, {r2}, k{rng.randint(j + 1, n)}")
    s += [f"k{n}:", "  addi s1, s1, -1", "  bnez s1, dis", "  ecall"]
    return "\n".join(s)


rng = random.Random(10)
hepsi, n_dot, n_nor = True, 0, 0
for _ in range(150):
    m = rastgele(rng)
    for tahmin, yon in (("yok", True), ("2bit", True), ("2bit", False)):
        t, b, ayni = iki(m, tahmin, yon)
        hepsi &= ayni
        n_dot += b.dagilim["dot4"]
        n_nor += b.dagilim["noron"]
kontrol(f"150 rastgele program × 3 ayar: iki işlemci aynı ({n_dot} dot4, {n_nor} noron çalıştı)", hepsi and n_dot and n_nor)
