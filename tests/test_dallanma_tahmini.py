"""Adım 8 testleri: dallanma tahmini (T9).

Çalıştırma (proje klasöründe):  uv run python tests/test_dallanma_tahmini.py

Kanıtlar:
  1. "yok" kipi Adım 6–7'deki sayıları birebir verir (geriye uyum).
  2. Tahmin sonucu DEĞİŞTİRMEZ, yalnızca süreyi: her yöntemde yazmaçlar tek çevrimle aynı.
  3. Elle hesap: 1+…+100 döngüsünde yalnızca 2 yanlış tahmin (ilk tur: tampon boş; son tur: çıkış).
  4. Perceptron, 2-bit'in yapamadığını yapar: "bir alınır bir alınmaz" desenini öğrenir.
  5. Sınıflandırmada boşaltma ~4.600 → birkaç on; skorlar Python ile birebir aynı kalır.
"""

import json
import random
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import cevir  # noqa: E402
from bom_calisma.python_siniflandirici import Donusturucu, Model, siniflandir  # noqa: E402
from bom_calisma.simulator import BoruHatti, Cekirdek, ayarlar_yukle  # noqa: E402
from bom_calisma.simulator.siniflandirma import SimulatorSiniflandirici  # noqa: E402
from bom_calisma.simulator.dallanma_tahmini import HedefTamponu, IkiBit, Perceptron  # noqa: E402

YONTEMLER = ("yok", "2bit", "perceptron")


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


def kos(metin, tahmin):
    p = cevir(metin)
    tek = Cekirdek(p).calistir()
    b = BoruHatti(p, tahmin=tahmin).calistir()
    ayni = b.neden == tek.neden == "ecall" and b.yazmaclar == tek.yazmaclar and b.komut_sayisi == tek.komut_sayisi \
        and b.cevrim == b.komut_sayisi + 4 + b.bekleme + b.bosaltma
    return b, ayni


# ------------------------------------------------------------------ parçalar tek tek
s = IkiBit(4, 1)
s.guncelle(0, True)
s.guncelle(0, True)
s.guncelle(0, True)
s.guncelle(0, True)
a = s.sayac[0]
s.guncelle(0, False)
kontrol(f"2-bit sayaç 3'te doyuyor, tek sürpriz kararı değiştirmiyor (3 → {s.sayac[0]}, hâlâ 'alınır')",
        a == 3 and s.sayac[0] == 2 and s.tahmin(0))
t = HedefTamponu(4)
t.yaz(0x10, 0x40, "dal")
kontrol("hedef tamponu: aynı satıra düşen başka adres (0x00) eşleşmiyor (etiket denetimi)",
        t.bul(0x10) == (0x10, 0x40, "dal") and t.bul(0x00) is None)
p = Perceptron(4, 12, 8)
for i in range(2000):
    p.guncelle(0, True)
kontrol(f"perceptron: eşik {p.esik} (= 1,93·12 + 14), 8-bit ağırlıklar −128..127 içinde kalıyor",
        p.esik == 37 and all(-128 <= w <= 127 for w in p.w[0]))
ay = ayarlar_yukle()["dallanma_tahmini"]
kontrol(f"simulator.json: varsayılan yöntem '{ay['yontem']}'", ay["yontem"] in ay["secenekler"])

# ------------------------------------------------------------------ elle hesaplanmış
DONGU = """
        li   t0, 100
        li   t1, 0
    d:  add  t1, t1, t0
        addi t0, t0, -1
        bnez t0, d
        ecall"""
b, ayni = kos(DONGU, "yok")
kontrol(f"'yok' = Adım 6: 1+…+100 → çevrim {b.cevrim} (505), boşaltma {b.bosaltma} (198)",
        ayni and (b.cevrim, b.bosaltma) == (505, 198))
for y in ("2bit", "perceptron"):
    b, ayni = kos(DONGU, y)
    kontrol(f"{y}: 1+…+100 → yanlış {b.tahmin['yanlis']} (ilk tur + çıkış), çevrim {b.cevrim} = 303+4+0+4",
            ayni and b.tahmin["yanlis"] == 2 and b.cevrim == 311)

ALTPROGRAM = """
        li   s0, 50
    d:  jal  ra, f
        addi s0, s0, -1
        bnez s0, d
        ecall
    f:  addi a0, a0, 1
        ret"""
b0, ayni0 = kos(ALTPROGRAM, "yok")
b2, ayni2 = kos(ALTPROGRAM, "2bit")
kontrol(f"alt program 50 kez: atlamalar (jal, ret) da tampondan tahmin ediliyor; boşaltma {b0.bosaltma} → {b2.bosaltma}",
        ayni0 and ayni2 and b0.bosaltma == 2 * (50 + 50 + 49) and b2.bosaltma <= 10)

DESEN = """
        li   t0, 200
        li   t1, 0
    d:  andi t2, t0, 1
        beqz t2, atla          # bir alınır, bir alınmaz
        addi t1, t1, 1
    atla: addi t0, t0, -1
        bnez t0, d
        ecall"""
sonuc = {y: kos(DESEN, y) for y in YONTEMLER}
i2, ip = sonuc["2bit"][0].tahmin["isabet"], sonuc["perceptron"][0].tahmin["isabet"]
kontrol(f"desen 'alınır, alınmaz, …': 2-bit isabet %{100 * i2:.1f}, perceptron %{100 * ip:.1f} (geçmişten öğreniyor)",
        all(a for _, a in sonuc.values()) and i2 < 0.6 and ip > 0.95)
kontrol(f"desende çevrim: yok {sonuc['yok'][0].cevrim}, 2-bit {sonuc['2bit'][0].cevrim}, perceptron {sonuc['perceptron'][0].cevrim}",
        sonuc["perceptron"][0].cevrim < sonuc["2bit"][0].cevrim < sonuc["yok"][0].cevrim)

# ------------------------------------------------------------------ rastgele programlar: tahmin sonucu değiştirmez
YAZ = ["t0", "t1", "t2", "a0", "a1", "a2"]
R = ["add", "sub", "and", "or", "xor", "sll", "srl", "sra", "slt", "sltu", "mul"]
I = ["addi", "andi", "ori", "xori", "slti", "sltiu"]


def rastgele_program(rng):
    s = [".data", "alan: .space 64", ".text", "la s0, alan", "li s1, 3"]
    n = rng.randint(10, 30)
    s.append("dis:")                                      # dış döngü 3 tur: geri dallanma da olsun
    for j in range(n):
        s.append(f"k{j}:")
        tur, rd, r1, r2 = rng.random(), rng.choice(YAZ), rng.choice(YAZ), rng.choice(YAZ)
        if tur < 0.4:
            s.append(f"  {rng.choice(R)} {rd}, {r1}, {r2}")
        elif tur < 0.6:
            s.append(f"  {rng.choice(I)} {rd}, {r1}, {rng.randint(-2048, 2047)}")
        elif tur < 0.7:
            s.append(f"  sw {r1}, {4 * rng.randint(0, 15)}(s0)")
        elif tur < 0.8:
            s.append(f"  lw {rd}, {4 * rng.randint(0, 15)}(s0)")
        else:
            s.append(f"  {rng.choice(['beq', 'bne', 'blt', 'bge', 'bltu', 'bgeu'])} {r1}, {r2}, k{rng.randint(j + 1, n)}")
    s += [f"k{n}:", "  addi s1, s1, -1", "  bnez s1, dis", "  ecall"]
    return "\n".join(s)


rng = random.Random(8)
hepsi, toplam_kosullu = True, 0
for _ in range(100):
    metin = rastgele_program(rng)
    for y in ("2bit", "perceptron"):
        b, ayni = kos(metin, y)
        hepsi &= ayni
        toplam_kosullu += b.tahmin["kosullu"]
kontrol(f"100 rastgele program × 2 yöntem: sonuçlar tek çevrimle birebir aynı ({toplam_kosullu} koşullu dallanma)",
        hepsi and toplam_kosullu > 0)

# ------------------------------------------------------------------ sınıflandırma (doğrulama bölümü)
model, d = Model.yukle(), Donusturucu.yukle()
sim = SimulatorSiniflandirici(model)
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
DOG = [(c, d.vektore_cevir(ham[52 + j])) for j, c in enumerate(cag) if c["bolum"] == "dogrulama"][:10]

ozet = {}
for y in YONTEMLER:
    sonuclar = [sim.siniflandir(x, tahmin=y) for _, x in DOG]
    ayni = all(s["skorlar"] == siniflandir(model, x)["skorlar"] for s, (_, x) in zip(sonuclar, DOG))
    ozet[y] = (np.mean([s["cevrim"] for s in sonuclar]), np.mean([s["bosaltma"] for s in sonuclar]),
               np.mean([s["tahmin"]["isabet"] for s in sonuclar]))
    kontrol(f"sınıflandırma, {y:<10}: skorlar Python ile aynı; ort. çevrim {ozet[y][0]:,.0f}, "
            f"boşaltma {ozet[y][1]:,.0f}, isabet %{100 * ozet[y][2]:.1f}", ayni)
kontrol(f"2-bit tahmin boşaltmayı {ozet['yok'][1]:,.0f} → {ozet['2bit'][1]:,.0f} çevrime indiriyor "
        f"(çevrim −%{100 * (1 - ozet['2bit'][0] / ozet['yok'][0]):.1f})",
        ozet["yok"][0] == 21010 and ozet["2bit"][1] < 100 and ozet["2bit"][0] < 17000)
