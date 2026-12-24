"""Benchmark (Adım 11): katman tablosu.

Çalıştırma (proje klasöründe):  uv run python -m bom_calisma.program_karsilastirma  [--cagri 25]

Hocanın katman akışındaki her katmanda TEK bir değişiklik yapılır ve çevrime etkisi ölçülür.
Her satır bir öncekinden yalnızca bir farkla ayrılır (zincir):

  Z0  başlangıç      RISC, veriler int32, boru hattı, yönlendirme yok, tahmin yok
  Z1  işlemci        + yönlendirme (forwarding)
  Z2  işlemci        + 2-bit dallanma tahmini
  Z3  veri           int32 → int8
  Z4  organizasyon   paketli okuma (lw ile 4 sayı), dot4 yok → kaydırarak açma
  Z5  işlemci (ISA)  + dot4 → hibrit
  Z6  assembly       döngü açma (4 kat) → hibrit_acik
  alt CISC           Z5'in yerine vdotm (satır başına tek komut)

Ayrıca: mimari × tahminci matrisi (yok / 2bit / perceptron).

Kurallar:
  - Yalnızca DOĞRULAMA bölümü çağrıları kullanılır (test bölümü Adım 11'in sonunda bir kez açılır).
  - Her yapılandırmada her çağrının 18 skoru + türü + puanı Python hesabıyla birebir aynı olmalı;
    değilse benchmark durur (yanlış ama hızlı bir program tabloya giremez).
  - Çevrim saniyeye çevrilmez (karar 19 Ara): tablo yalnızca çevrim ve komut sayısı verir.

Çıktı: ekrana tablo + sonuclar/katman_tablosu.json
"""

import argparse
import json
import time
from pathlib import Path

import numpy as np

from .assembler import Program, cevir, komut_seti_yukle
from .python_siniflandirici import Donusturucu, Model, siniflandir
from .simulator.bellek import ayarlar_yukle
from .simulator.boru_hatti import BoruHatti
from .simulator.siniflandirma import KOK, PROGRAM_KLASORU, SimulatorSiniflandirici

SONUC_DOSYA = KOK / "sonuclar" / "katman_tablosu.json"
KARSILASTIRMA = PROGRAM_KLASORU / "karsilastirma"
INT32_VEKTOR, INT32_AGIRLIK = 4096, 8192      # risc_int32.asm'deki adresler


# NE İŞE YARAR: Doğrulama bölümünün ilk n çağrısının 128'lik int8 vektörlerini verir (bge-m3 önbelleğinden).
def dogrulama_vektorleri(n: int) -> list:
    cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
    ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
    d = Donusturucu.yukle()
    secilen = [(c["id"], d.vektore_cevir(ham[52 + j])) for j, c in enumerate(cag) if c["bolum"] == "dogrulama"]
    assert all(c["bolum"] == "dogrulama" for c in cag if c["id"] in {i for i, _ in secilen})
    return secilen[:n]


# NE İŞE YARAR: Bir programı, bir çağrı için hazırlanmış bellekle boru hattında çalıştırır; sonucu okur.
class Kosucu:
    def __init__(self, model: Model):
        self.model = model
        self.ks = komut_seti_yukle()
        self.ayarlar = ayarlar_yukle()
        self.sim = SimulatorSiniflandirici(model, self.ayarlar, self.ks)   # int8 bellek görüntüsü buradan
        self.yer = self.sim.yer
        self.programlar = dict(self.sim.programlar)
        for ad in ("risc_int32", "risc_paketli"):
            self.programlar[ad] = cevir((KARSILASTIRMA / f"{ad}.asm").read_text(encoding="utf-8"), self.ks)

    # Bellek: int8 programlar için servisle aynı görüntü; int32 için vektör ve ağırlıklar 4'er bayt.
    def bellek(self, program: str, x8: np.ndarray) -> bytearray:
        veri = bytearray(self.sim.goruntu)
        if program == "risc_int32":
            veri.extend(bytes(INT32_AGIRLIK + 18 * 128 * 4 - len(veri)))
            v = x8.astype("<i4").tobytes()
            w = self.model.agirlik.astype("<i4").tobytes()
            veri[INT32_VEKTOR:INT32_VEKTOR + len(v)] = v
            veri[INT32_AGIRLIK:INT32_AGIRLIK + len(w)] = w
        else:
            y = self.yer["cagri_vektoru"]
            veri[y:y + 128] = x8.astype(np.int8).tobytes()
        return veri

    def calistir(self, program: str, x8: np.ndarray, yonlendirme: bool, tahmin: str) -> dict:
        p0 = self.programlar[program]
        p = Program(komutlar=p0.komutlar, veri=self.bellek(program, x8), kaynak=p0.kaynak)
        cpu = BoruHatti(p, self.ayarlar, self.ks, yonlendirme=yonlendirme, iz=False, tahmin=tahmin)
        s = cpu.calistir()
        if s.neden != "ecall":
            raise RuntimeError(f"{program}: simülatör durdu: {s.neden}")
        y = self.yer
        return {"skorlar": [cpu.veri.oku(y["skorlar"] + 4 * k, 4) for k in range(18)],
                "kazanan": cpu.veri.oku(y["sonuc"], 4), "puan": cpu.veri.oku(y["sonuc"] + 4, 4),
                "cevrim": s.cevrim, "komut": s.komut_sayisi, "bekleme": s.bekleme,
                "bosaltma": s.bosaltma, "ek_cevrim": s.ek_cevrim}


# NE İŞE YARAR: Bir yapılandırmayı bütün çağrılarda çalıştırır; doğruluğu denetler, ortalamaları döndürür.
def olc(k: Kosucu, cagrilar: list, program: str, yonlendirme: bool = True, tahmin: str = "2bit") -> dict:
    toplam = {"cevrim": 0, "komut": 0, "bekleme": 0, "bosaltma": 0, "ek_cevrim": 0}
    for cid, x8 in cagrilar:
        r = k.calistir(program, x8, yonlendirme, tahmin)
        p = siniflandir(k.model, x8)
        if (r["skorlar"] != list(p["skorlar"]) or k.model.turler[r["kazanan"]] != p["olay_turu"]
                or r["puan"] != p["anlam_puani"]):
            raise AssertionError(f"{program} ({tahmin}, yönlendirme={yonlendirme}): {cid} Python'dan farklı")
        for a in toplam:
            toplam[a] += r[a]
    n = len(cagrilar)
    o = {a: v / n for a, v in toplam.items()}
    o["cpi"] = o["cevrim"] / o["komut"]
    o["dogru"] = f"{n}/{n}"
    return o


VERI_BAYT = {"risc_int32": 128 * 4 + 18 * 128 * 4}           # vektör + ağırlıklar
ZINCIR = [
    # (kod, katman, değişiklik, program, yönlendirme, tahmin)
    ("Z0", "başlangıç", "RISC, int32 veri, boru hattı; yönlendirme yok, tahmin yok", "risc_int32", False, "yok"),
    ("Z1", "işlemci", "+ yönlendirme (forwarding)", "risc_int32", True, "yok"),
    ("Z2", "işlemci", "+ 2-bit dallanma tahmini", "risc_int32", True, "2bit"),
    ("Z3", "veri", "int32 → int8 (lb)", "risc", True, "2bit"),
    ("Z4", "organizasyon", "paketli okuma (lw, 4 sayı), dot4 yok → kaydırarak açma", "risc_paketli", True, "2bit"),
    ("Z5", "işlemci (ISA)", "+ dot4 → hibrit", "hibrit", True, "2bit"),
    ("Z6", "assembly", "döngü 4 kat açık → hibrit_acik", "hibrit_acik", True, "2bit"),
    ("alt", "işlemci (ISA)", "Z5 yerine CISC: vdotm", "cisc", True, "2bit"),
]
MATRIS_PROGRAMLAR = ["risc", "risc_paketli", "hibrit", "hibrit_acik", "cisc"]
TAHMINLER = ["yok", "2bit", "perceptron"]


def main() -> None:
    ap = argparse.ArgumentParser(description="Katman tablosu (Adım 11)")
    ap.add_argument("--cagri", type=int, default=25, help="doğrulama çağrısı sayısı (varsayılan 25)")
    arg = ap.parse_args()

    bas = time.time()
    model = Model.yukle()
    k = Kosucu(model)
    cagrilar = dogrulama_vektorleri(arg.cagri)
    print(f"Katman tablosu · {len(cagrilar)} doğrulama çağrısı · her yapılandırma Python hesabıyla denetlenir\n")

    onbellek = {}

    def al(program, yon, tah):
        anahtar = (program, yon, tah)
        if anahtar not in onbellek:
            onbellek[anahtar] = olc(k, cagrilar, program, yon, tah)
        return onbellek[anahtar]

    # ---------------- zincir
    Z0A = "Z0'a göre"
    print(f"{'':4}{'katman':<14}{'değişiklik':<56}{'komut':>8}{'çevrim':>9}{'CPI':>6}"
          f"{'bekl.':>7}{'boşal.':>7}{'çok-çv.':>8}{'veri B':>8}{'öncekine':>10}{Z0A:>10}")
    satirlar, onceki, ilk = [], None, None
    for kod, katman, degisiklik, program, yon, tah in ZINCIR:
        o = al(program, yon, tah)
        veri_b = VERI_BAYT.get(program, 128 + 18 * 128)
        temel = next(s["cevrim"] for s in satirlar if s["kod"] == "Z4") if kod == "alt" else (onceki["cevrim"] if onceki else None)
        ilk = ilk or o["cevrim"]
        hiz = temel / o["cevrim"] if temel else 1.0
        satir = {"kod": kod, "katman": katman, "degisiklik": degisiklik, "program": program,
                 "yonlendirme": yon, "tahmin": tah, "veri_bayt": veri_b, **o,
                 "oncekine_gore": hiz, "baslangica_gore": ilk / o["cevrim"]}
        satirlar.append(satir)
        if kod != "alt":
            onceki = o
        print(f"{kod:<4}{katman:<14}{degisiklik:<56}{o['komut']:>8,.0f}{o['cevrim']:>9,.0f}{o['cpi']:>6.2f}"
              f"{o['bekleme']:>7,.0f}{o['bosaltma']:>7,.0f}{o['ek_cevrim']:>8,.0f}{veri_b:>8,}"
              f"{'×' + format(hiz, '.2f'):>10}{'×' + format(ilk / o['cevrim'], '.2f'):>10}")
    print("     (alt satırın 'öncekine' sütunu Z4'e göre; çevrimler çağrı başına ortalama)")

    # ---------------- matris
    print(f"\nMimari × tahminci (çağrı başına ortalama çevrim; yönlendirme açık)\n")
    print(f"{'program':<14}" + "".join(f"{t:>12}" for t in TAHMINLER) + "   en iyi")
    matris = {}
    for program in MATRIS_PROGRAMLAR:
        matris[program] = {t: al(program, True, t)["cevrim"] for t in TAHMINLER}
        en_iyi = min(matris[program], key=matris[program].get)
        print(f"{program:<14}" + "".join(f"{matris[program][t]:>12,.0f}" for t in TAHMINLER) + f"   {en_iyi}")

    SONUC_DOSYA.parent.mkdir(exist_ok=True)
    SONUC_DOSYA.write_text(json.dumps({
        "aciklama": "Adım 11 katman tablosu. Çevrimler çağrı başına ortalama; her yapılandırma Python ile birebir.",
        "cagri_sayisi": len(cagrilar), "cagri_bolumu": "dogrulama",
        "zincir": satirlar, "mimari_tahminci": matris}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nkaydedildi: {SONUC_DOSYA.relative_to(KOK)} · {len(onbellek)} yapılandırma · {time.time() - bas:.0f} sn")


if __name__ == "__main__":
    main()
