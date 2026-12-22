"""İşlemciyi FPGA için sentezler: kaç MHz çalışır, ne kadar yer kaplar?  (Lattice ECP5-25F, hız sınıfı 6)

  pip install yowasp-yosys yowasp-nextpnr-ecp5
  python verilog/sentez.py --tekrar 5

Yerleştirme rastgele bir başlangıçla yapıldığı için MHz her koşuda biraz değişir; bu yüzden her
yapılandırma "tekrar" kez yerleştirilir, ortanca ve aralık yazılır. FPGA kartı gerekmez.
"""

import argparse
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BURASI = Path(__file__).resolve().parent
YAPILANDIRMALAR = {
    "RISC (yalnızca mul)": {"DOT4_VAR": 0, "VDOTM_VAR": 0},
    "Hibrit (+ dot4)": {"DOT4_VAR": 1, "VDOTM_VAR": 0},
    "CISC (+ vdotm)": {"DOT4_VAR": 0, "VDOTM_VAR": 1},
    "Hibrit, tahmin yok": {"DOT4_VAR": 1, "VDOTM_VAR": 0, "TAHMIN": 0},
}
HUCRE = {"LUT": "LUT4", "taşıma": "CCU2C", "dağıtık RAM": "TRELLIS_DPR16X4", "flip-flop": "TRELLIS_FF",
         "çarpıcı": "MULT18X18D", "blok RAM": "DP16KD"}


def calistir(komut: list, klasor: Path) -> str:
    s = subprocess.run(komut, cwd=klasor, capture_output=True, text=True, encoding="utf-8")
    if s.returncode:
        sys.exit(f"HATA: {komut[0]}\n{(s.stdout + s.stderr)[-2000:]}")
    return s.stdout + s.stderr


# NE İŞE YARAR: Verilog → kapı listesi (yosys). Hücre sayılarını döndürür.
def sentezle(sira: int, ayar: dict, klasor: Path) -> dict:
    kaynak = " ".join(f"rtl/{f.name}" for f in sorted((BURASI / "rtl").glob("*.v")))
    param = " ".join(f"-set {k} {v}" for k, v in ayar.items())
    calistir(["yowasp-yosys", "-p",
              f'read_verilog -sv -Irtl {kaynak}; chparam -set PROGRAM "program.hex" {param} islemci; '
              f"synth_ecp5 -top islemci -json {sira}.json; tee -o {sira}.stat stat"], klasor)
    rapor = (klasor / f"{sira}.stat").read_text(encoding="utf-8")
    sayilar = {}
    for ad, hucre in HUCRE.items():
        m = re.search(rf"^\s*(\d+)\s+{hucre}\s*$", rapor, re.M)
        sayilar[ad] = int(m.group(1)) if m else 0
    return sayilar


# NE İŞE YARAR: Kapıları çipe yerleştirir ve yolları çizer (nextpnr); en yüksek saat hızını döndürür (MHz).
def yerlestir(is_: tuple) -> float:
    sira, tohum, klasor = is_
    calistir(["yowasp-nextpnr-ecp5", "--25k", "--package", "CABGA381", "--speed", "6", "--json", f"{sira}.json",
              "--lpf-allow-unconstrained", "--timing-allow-fail", "--freq", "80", "--seed", str(tohum),
              "--report", f"{sira}_{tohum}.rapor"], klasor)
    fmax = json.loads((klasor / f"{sira}_{tohum}.rapor").read_text(encoding="utf-8"))["fmax"]
    return next(iter(fmax.values()))["achieved"]


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--tekrar", type=int, default=5)
    a = a.parse_args()
    with tempfile.TemporaryDirectory() as g, ThreadPoolExecutor(os.cpu_count()) as havuz:
        g = Path(g)
        (g / "rtl").mkdir()
        for f in (BURASI / "rtl").iterdir():
            (g / "rtl" / f.name).write_bytes(f.read_bytes())
        calistir([sys.executable, str(BURASI / "dogrula.py"), "--hex", "hibrit", "-o", str(g / "program.hex")], g)
        for sira, (ad, ayar) in enumerate(YAPILANDIRMALAR.items()):
            h = sentezle(sira, ayar, g)
            mhz = list(havuz.map(yerlestir, [(sira, t, g) for t in range(1, a.tekrar + 1)]))
            print(f"{ad}\n   {statistics.median(mhz):.1f} MHz (ortanca; {min(mhz):.1f}–{max(mhz):.1f}, {a.tekrar} yerleştirme)  ·  "
                  + ", ".join(f"{v} {k}" for k, v in h.items()), flush=True)


if __name__ == "__main__":
    main()
