"""Verilog işlemciyi Python simülatörüyle karşılaştırır (hakem: src/bom_calisma/simulator/boru_hatti.py).

  python verilog/dogrula.py                      25 doğrulama çağrısı × 4 program + 300 rastgele program
  python verilog/dogrula.py --rastgele 2000      daha çok rastgele program
  python verilog/dogrula.py --hex risc -o p.hex  programı sentez için .hex dosyasına çevirir
  python verilog/dogrula.py --dalga hibrit -o dalga.vcd   bir çağrının dalga formu (GTKWave ile açılır)

Her koşuda bakılan: 32 yazmaç, 64 KB bellek, çevrim, komut, bekleme, boşaltma, ek çevrim, dallanma ve
yanlış tahmin sayısı. Hepsi birebir aynı olmalı. Gerekenler: iverilog ve numpy.
"""

import argparse
import copy
import json
import random
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

BURASI = Path(__file__).resolve().parent
KOK = BURASI.parent
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import Program, cevir  # noqa: E402
from bom_calisma.python_siniflandirici import Donusturucu, Model  # noqa: E402
from bom_calisma.simulator import BoruHatti, ayarlar_yukle  # noqa: E402
from bom_calisma.simulator.siniflandirma import PROGRAMLAR, SimulatorSiniflandirici  # noqa: E402

TAHMIN = {"yok": 0, "2bit": 1, "perceptron": 2}
ALANLAR = ("çevrim", "komut", "bekleme", "boşaltma", "ek çevrim", "koşullu dallanma", "yanlış tahmin")


# NE İŞE YARAR: Baytları 32-bit little-endian kelimeler olarak .hex dosyasına yazar ($readmemh biçimi).
def hex_yaz(dosya: Path, kelimeler) -> None:
    dosya.write_text("\n".join(f"{int(k):08x}" for k in kelimeler) + "\n", encoding="ascii")


# NE İŞE YARAR: Testbench'i verilen parametrelerle derler. Her yapılandırma bir kez derlenir.
class Derleyici:
    def __init__(self, klasor: Path):
        self.klasor, self.hazir = klasor, {}

    def derle(self, yonlendirme: bool, tahmin: str, vdotm_yazmac: bool) -> Path:
        ayar = (int(yonlendirme), TAHMIN[tahmin], int(vdotm_yazmac))
        if ayar not in self.hazir:
            cikti = self.klasor / ("islemci_%d%d%d.vvp" % ayar)
            subprocess.run(["iverilog", "-g2012", "-I", str(BURASI / "rtl"), "-s", "tb_islemci", "-o", str(cikti),
                            f"-Ptb_islemci.YONLENDIRME={ayar[0]}", f"-Ptb_islemci.TAHMIN={ayar[1]}",
                            f"-Ptb_islemci.VDOTM_YAZMAC={ayar[2]}", str(BURASI / "test" / "tb_islemci.v"),
                            *map(str, sorted((BURASI / "rtl").glob("*.v")))], check=True)
            self.hazir[ayar] = cikti
        return self.hazir[ayar]


# NE İŞE YARAR: Bir programı iki tarafta da çalıştırır; farkları liste olarak döndürür (boş = aynı).
def karsilastir(vvp: Path, p: Program, ay: dict, yonlendirme: bool, tahmin: str, dalga: Path = None) -> tuple:
    boru = BoruHatti(p, ay, iz=False, yonlendirme=yonlendirme, tahmin=tahmin)
    s = boru.calistir()
    with tempfile.TemporaryDirectory() as g:
        g = Path(g)
        veri = bytes(p.veri).ljust(ay["bellek"]["veri_bellegi_bayt"], b"\0")
        hex_yaz(g / "k.hex", p.komutlar + [0] * (4096 - len(p.komutlar)))
        hex_yaz(g / "v.hex", np.frombuffer(veri, "<u4"))
        subprocess.run(["vvp", "-n", str(vvp), "+komut=k.hex", "+veri=v.hex", "+cikti=c.txt", "+bellek=b.hex",
                        *(["+dalga=d.vcd"] if dalga else [])], cwd=g, check=True, stdout=subprocess.DEVNULL)
        if dalga:
            shutil.copy(g / "d.vcd", dalga)
        satirlar = (g / "c.txt").read_text().split("\n")
        bellek = np.array([int(x, 16) for x in (g / "b.hex").read_text().split("\n")
                           if x and not x.startswith("//")], "<u4").tobytes()
    bitti, hata, *olcum = map(int, satirlar[0].split())
    beklenen = [s.cevrim, s.komut_sayisi, s.bekleme, s.bosaltma, s.ek_cevrim, s.tahmin["kosullu"], s.tahmin["yanlis"]]
    fark = [f"{ad}: Python {b}, Verilog {v}" for ad, b, v in zip(ALANLAR, beklenen, olcum) if b != v]
    if (s.neden == "ecall") != (bitti == 1 and hata == 0):
        fark.append(f"bitiş: Python '{s.neden}', Verilog bitti={bitti} hata={hata}")
    yazmac = list(map(int, satirlar[1:33]))
    fark += [f"x{i}: Python {a}, Verilog {b}" for i, (a, b) in enumerate(zip(s.yazmaclar, yazmac)) if a != b]
    if bellek != bytes(boru.veri.bayt):
        fark.append("veri belleği farklı")
    return fark, s


# ------------------------------------------------------------------ rastgele program üreteci
# NE İŞE YARAR: Sık çakışan (az yazmaç), dallanan, döngülü, fonksiyon çağıran, bazen hatalı programlar üretir.
#   Döngüler sayaçlıdır (s11), yani program mutlaka biter. s10: veri alanının başı.
def rastgele_program(r: random.Random) -> str:
    Y = ["t0", "t1", "t2", "a0", "a1", "zero"]
    R = "add sub and or xor sll srl sra slt sltu mul dot4".split()
    I = "addi andi ori xori slti sltiu".split()
    satir = ["li s10, 1024"] + [f"li {y}, {r.randint(-2**31, 2**31 - 1)}" for y in Y[:5]]
    sayac = [0]

    def y():
        return r.choice(Y)

    def komut():
        z = r.random()
        if z < 0.40:
            return f"{r.choice(R)} {y()}, {y()}, {y()}"
        if z < 0.55:
            return f"{r.choice(I)} {y()}, {y()}, {r.randint(-2048, 2047)}"
        if z < 0.62:
            return f"{r.choice(['slli', 'srli', 'srai'])} {y()}, {y()}, {r.randint(0, 31)}"
        if z < 0.80:
            ad, boy = r.choice([("lb", 1), ("lbu", 1), ("lh", 2), ("lhu", 2), ("lw", 4)])
            return f"{ad} {y()}, {r.randrange(-64, 64, boy)}(s10)"
        if z < 0.93:
            ad, boy = r.choice([("sb", 1), ("sh", 2), ("sw", 4)])
            return f"{ad} {y()}, {r.randrange(-64, 64, boy)}(s10)"
        return f"{r.choice(['lui', 'auipc'])} {y()}, {r.randint(0, 0xFFFFF)}"

    def blok(derinlik):
        for _ in range(r.randint(1, 6)):
            z = r.random()
            sayac[0] += 1
            e = f"e{sayac[0]}"
            if z < 0.55:
                satir.append(komut())
            elif z < 0.75:                                           # ileri dallanma
                satir.append(f"{r.choice('beq bne blt bge bltu bgeu'.split())} {y()}, {y()}, {e}")
                satir.extend(komut() for _ in range(r.randint(0, 3)))
                satir.append(f"{e}:")
            elif z < 0.87 and derinlik == 0:                         # sayaçlı döngü
                satir.append(f"li s11, {r.randint(1, 12)}")
                satir.append(f"{e}:")
                if r.random() < 0.8:
                    blok(1)
                satir.append("addi s11, s11, -1")
                satir.append(f"bnez s11, {e}")
            elif z < 0.92:
                satir.append("jal ra, fonk")
            elif z < 0.95:
                satir.append(f"j {e}")
                satir.append(komut())
                satir.append(f"{e}:")
            elif z < 0.97:                                           # uzunluk yazmaç kipinde rd'den okunur
                satir.append(f"li a6, {r.randint(1000, 1100)}")
                satir.append(f"li a7, {r.randint(1000, 1100)}")
                satir.append(f"li a2, {r.randint(0, 40)}")
                satir.append("vdotm a2, a6, a7")
                satir.append(f"add {y()}, a2, {y()}")

    for _ in range(r.randint(2, 6)):
        blok(0)
    if r.random() < 0.15:                                            # istisna: hizasız, bellek dışı, geçersiz
        satir.append(r.choice(["lw t0, 2(s10)", "sh t0, 1(s10)", "li a3, 65536\nsw t0, 0(a3)",
                               "li a3, -4\nlb t0, 0(a3)", "li a3, 20000\njr a3", "li a3, 6\njr a3"]))
        satir.append(komut())
    satir += ["sw t0, 100(s10)", "ecall", "fonk:", komut(), komut(), "ret"]
    return "\n".join(satir)


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--rastgele", type=int, default=300)
    a.add_argument("--cagri", type=int, default=25)
    a.add_argument("--hex", choices=list(PROGRAMLAR))
    a.add_argument("--dalga", choices=list(PROGRAMLAR))
    a.add_argument("-o", type=Path, help="--hex ve --dalga için çıktı dosyası")
    secenek, a = a, a.parse_args()
    if (a.hex or a.dalga) and not a.o:
        secenek.error("-o ile çıktı dosyasını ver")
    ay = ayarlar_yukle()

    if a.hex:
        p = cevir((KOK / "program" / PROGRAMLAR[a.hex]).read_text(encoding="utf-8"))
        hex_yaz(a.o, p.komutlar + [0] * (4096 - len(p.komutlar)))
        return

    hatali = 0

    def yaz(ad, farklar):
        nonlocal hatali
        hatali += bool(farklar)
        print(("HATA   " if farklar else "TAMAM  ") + ad)
        for f in farklar[:8]:
            print("         " + f)

    with tempfile.TemporaryDirectory() as g, ThreadPoolExecutor() as havuz:
        d = Derleyici(Path(g))

        # ---------- 1. gerçek iş: doğrulama çağrıları (test bölümü kullanılmaz)
        model = Model.yukle()
        sim = SimulatorSiniflandirici(model)
        cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
        ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
        donus = Donusturucu.yukle()
        X = [donus.vektore_cevir(ham[52 + j]) for j, c in enumerate(cag) if c["bolum"] == "dogrulama"][:a.cagri]
        vvp = d.derle(True, "2bit", False)

        def cagri_programi(m, x):
            veri = bytearray(sim.goruntu)
            adr = sim.yer["cagri_vektoru"]
            veri[adr:adr + len(x)] = x.astype(np.int8).tobytes()
            return Program(komutlar=sim.programlar[m].komutlar, veri=veri)

        if a.dalga:
            _, s = karsilastir(vvp, cagri_programi(a.dalga, X[0]), ay, True, "2bit", a.o)
            print(f"{a.o}: {s.cevrim} çevrim")
            return
        for m in PROGRAMLAR:
            programlar = [cagri_programi(m, x) for x in X]
            sonuc = list(havuz.map(lambda p: karsilastir(vvp, p, ay, True, "2bit"), programlar))
            ort = sum(s.cevrim for _, s in sonuc) / len(sonuc)
            yaz(f"{m:12} {sum(not f for f, _ in sonuc)}/{len(X)} çağrı birebir aynı · ortalama {ort:.2f} çevrim",
                [x for f, _ in sonuc for x in f])

        # ---------- 2. rastgele programlar, her yapılandırma sırayla
        ayarlar = [(y, t, v) for y in (True, False) for t in TAHMIN for v in (False, True)]
        for ayar in ayarlar:
            d.derle(*ayar)

        def dene(tohum):
            y, t, v = ayarlar[tohum % len(ayarlar)]
            ay2 = copy.deepcopy(ay)
            if v:
                ay2["cisc"]["vdotm_uzunluk"] = "yazmac"
            metin = rastgele_program(random.Random(tohum))
            fark, s = karsilastir(d.derle(y, t, v), cevir(metin), ay2, y, t)
            return [f"tohum {tohum} {(y, t, v)}: {x}" for x in fark], s

        sonuc = list(havuz.map(dene, range(a.rastgele)))
        if sonuc:
            istisna = sum(s.neden != "ecall" for _, s in sonuc)
            yaz(f"rastgele     {sum(not f for f, _ in sonuc)}/{len(sonuc)} program birebir aynı · {len(ayarlar)} yapılandırma · "
                f"{sum(s.komut_sayisi for _, s in sonuc):,} komut · {istisna} tanesi istisnayla durdu",
                [x for f, _ in sonuc for x in f])

    print("\nHEPSİ AYNI" if not hatali else f"\n{hatali} FARKLI GRUP")
    sys.exit(bool(hatali))


if __name__ == "__main__":
    main()
