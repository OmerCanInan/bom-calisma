"""Program karşılaştırması: aynı iş, üç program (belge 3.10.3, 4.3.1; kriter K1, K5, K6).

Çalıştırma (proje klasöründe):  uv run python -m bom_calisma.program_karsilastirma  [--cagri 25]

  risc    standart        lb + mul, 128 tur
  hibrit  dört çarpımlı   lw + dot4, 32 tur
  noron   satır nöronlu   noron, döngü yok

Her program, dallanma tahmini kapalı ve açıkken çalıştırılır. Ölçülenler: çevrim, komut, bekleme,
boşaltma ve bellek erişimi (çağrı başına ortalama).

Kurallar:
  - Yalnızca DOĞRULAMA bölümü çağrıları kullanılır (test bölümü bir kez açıldı, yinelenmez).
  - Her çalıştırmada 18 skor + tür + puan Python hesabıyla birebir aynı olmalı; değilse ölçüm durur
    (yanlış ama hızlı bir program tabloya giremez).
  - Çevrim saniyeye çevrilmez.

Çıktı: ekrana tablo + sonuclar/program_karsilastirma.json
"""

import argparse
import json
import time

import numpy as np

from .assembler import Program, komut_seti_yukle
from .python_siniflandirici import Donusturucu, Model, siniflandir
from .simulator.bellek import ayarlar_yukle
from .simulator.boru_hatti import BoruHatti
from .simulator.siniflandirma import KOK, SimulatorSiniflandirici

SONUC_DOSYA = KOK / "sonuclar" / "program_karsilastirma.json"
PROGRAM_ADI = {"risc": "standart", "hibrit": "dört çarpımlı", "noron": "satır nöronlu"}
TAHMINLER = ["yok", "2bit"]
OLCULER = ("cevrim", "komut", "bekleme", "bosaltma", "ek_cevrim", "bellek_okuma", "bellek_yazma", "agirlik_okuma")


# NE İŞE YARAR: Doğrulama bölümünün ilk n çağrısının 128'lik int8 vektörlerini verir (bge-m3 önbelleğinden).
def dogrulama_vektorleri(n: int) -> list:
    cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
    ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
    d = Donusturucu.yukle()
    return [(c["id"], d.vektore_cevir(ham[52 + j])) for j, c in enumerate(cag) if c["bolum"] == "dogrulama"][:n]


# NE İŞE YARAR: Bir programı, bir çağrı için hazırlanmış bellekle boru hattında çalıştırır; sonucu okur.
#   Bellek görüntüsü ve nöronun dolu ağırlık belleği servisle aynı yerden gelir (SimulatorSiniflandirici).
class Kosucu:
    def __init__(self, model: Model):
        self.model = model
        self.ks = komut_seti_yukle()
        self.ayarlar = ayarlar_yukle()
        self.sim = SimulatorSiniflandirici(model, self.ayarlar, self.ks)
        self.yer = self.sim.yer
        self.programlar = dict(self.sim.programlar)

    def bellek(self, x8: np.ndarray) -> bytearray:
        veri = bytearray(self.sim.goruntu)
        y = self.yer["cagri_vektoru"]
        veri[y:y + 128] = x8.astype(np.int8).tobytes()
        return veri

    def calistir(self, program: str, x8: np.ndarray, yonlendirme: bool = True, tahmin: str = "2bit") -> dict:
        p0 = self.programlar[program]
        p = Program(komutlar=p0.komutlar, veri=self.bellek(x8), kaynak=p0.kaynak)
        cpu = BoruHatti(p, self.ayarlar, self.ks, yonlendirme=yonlendirme, iz=False, tahmin=tahmin, agirlik=self.sim.agirlik)
        s = cpu.calistir()
        if s.neden != "ecall":
            raise RuntimeError(f"{program}: simülatör durdu: {s.neden}")
        y = self.yer
        return {"skorlar": [cpu.veri.oku(y["skorlar"] + 4 * k, 4) for k in range(18)],
                "kazanan": cpu.veri.oku(y["sonuc"], 4), "puan": cpu.veri.oku(y["sonuc"] + 4, 4),
                "cevrim": s.cevrim, "komut": s.komut_sayisi, "bekleme": s.bekleme, "bosaltma": s.bosaltma,
                "ek_cevrim": s.ek_cevrim, "bellek_okuma": s.bellek_okuma, "bellek_yazma": s.bellek_yazma,
                "agirlik_okuma": s.agirlik_okuma}


# NE İŞE YARAR: Bir programı bütün çağrılarda çalıştırır; doğruluğu denetler, ortalamaları döndürür.
def olc(k: Kosucu, cagrilar: list, program: str, tahmin: str = "2bit") -> dict:
    toplam = dict.fromkeys(OLCULER, 0)
    for cid, x8 in cagrilar:
        r = k.calistir(program, x8, tahmin=tahmin)
        p = siniflandir(k.model, x8)
        if (r["skorlar"] != list(p["skorlar"]) or k.model.turler[r["kazanan"]] != p["olay_turu"]
                or r["puan"] != p["anlam_puani"]):
            raise AssertionError(f"{program} ({tahmin}): {cid} Python'dan farklı")
        for a in toplam:
            toplam[a] += r[a]
    return {a: v / len(cagrilar) for a, v in toplam.items()}


def main() -> None:
    ap = argparse.ArgumentParser(description="Üç programın karşılaştırması")
    ap.add_argument("--cagri", type=int, default=25, help="doğrulama çağrısı sayısı (varsayılan 25)")
    arg = ap.parse_args()

    bas = time.time()
    k = Kosucu(Model.yukle())
    cagrilar = dogrulama_vektorleri(arg.cagri)
    print(f"Program karşılaştırması · {len(cagrilar)} doğrulama çağrısı · her çalıştırma Python ile birebir denetlendi\n")
    print(f"{'program':<16}{'tahmin':<8}{'çevrim':>9}{'komut':>9}{'bekleme':>9}{'boşaltma':>10}"
          f"{'veri okuma':>12}{'veri yazma':>12}{'ağırlık ok.':>13}{'hızlanma':>10}")
    satirlar, taban = [], None
    for program, ad in PROGRAM_ADI.items():
        for tahmin in TAHMINLER:
            o = olc(k, cagrilar, program, tahmin)
            if program == "risc" and tahmin == "2bit":
                taban = o["cevrim"]
            hiz = taban / o["cevrim"] if taban else None
            satirlar.append({"program": program, "ad": ad, "tahmin": tahmin, **o, "standarda_gore": hiz})
            print(f"{ad:<16}{tahmin:<8}{o['cevrim']:>9,.0f}{o['komut']:>9,.0f}{o['bekleme']:>9,.0f}{o['bosaltma']:>10,.0f}"
                  f"{o['bellek_okuma']:>12,.0f}{o['bellek_yazma']:>12,.0f}{o['agirlik_okuma']:>13,.0f}"
                  f"{'×' + format(hiz, '.1f') if hiz else '-':>10}")
    print(f"\nAçılışta bir kez: ağırlık kopyalama {k.sim.kopyalama_cevrimi:,} çevrim")

    SONUC_DOSYA.parent.mkdir(exist_ok=True)
    SONUC_DOSYA.write_text(json.dumps({
        "aciklama": "Üç programın çağrı başına ortalamaları. Her çalıştırma Python hesabıyla birebir aynı.",
        "cagri_sayisi": len(cagrilar), "cagri_bolumu": "dogrulama",
        "kopyalama_cevrimi": k.sim.kopyalama_cevrimi, "programlar": satirlar}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    print(f"kaydedildi: {SONUC_DOSYA.relative_to(KOK)} · {time.time() - bas:.0f} sn")


if __name__ == "__main__":
    main()
