"""Ölçüm betiklerinin testleri: üç programın karşılaştırması ve senaryolar.

Çalıştırma (proje klasöründe):  uv run python tests/test_program_karsilastirma.py

Kanıtlar:
  1. Üç program 10 doğrulama çağrısında Python ile birebir; iki işlemci aynı.
  2. Ölçüm yalnızca doğrulama bölümünü kullanıyor; yanlış program tabloya giremiyor.
  3. Senaryoların kısayolu: simülatör deterministik; çağrılar yalnızca doğrulama bölümünden.
"""

import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import Program, cevir  # noqa: E402
from bom_calisma.program_karsilastirma import PROGRAM_ADI, Kosucu, dogrulama_vektorleri, olc  # noqa: E402
from bom_calisma.python_siniflandirici import Model  # noqa: E402
from bom_calisma.simulator import BoruHatti, Cekirdek  # noqa: E402
from bom_calisma.yuk_senaryolari import dogrulama_cagrilari  # noqa: E402


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


k = Kosucu(Model.yukle())
CAG = dogrulama_vektorleri(10)

# ------------------------------------------------------------------ 1. doğruluk
O = {ad: olc(k, CAG, ad) for ad in PROGRAM_ADI}          # farklıysa olc() durdurur
liste = ", ".join(f"{a} {o['cevrim']:,.0f}" for a, o in O.items())
kontrol(f"üç program 10 çağrıda Python ile birebir ({liste} çevrim)", True)
for ad in PROGRAM_ADI:
    p0 = k.programlar[ad]
    p = Program(komutlar=p0.komutlar, veri=k.bellek(CAG[0][1]), kaynak=p0.kaynak)
    t = Cekirdek(p, k.ayarlar, k.ks, agirlik=k.sim.agirlik).calistir()
    b = BoruHatti(p, k.ayarlar, k.ks, iz=False, agirlik=k.sim.agirlik).calistir()
    kontrol(f"{ad:<6}: tek çevrimli = boru hattı; çevrim = komut + 4 + bekleme + boşaltma + ek ({b.cevrim:,})",
            t.yazmaclar == b.yazmaclar and t.komut_sayisi == b.komut_sayisi
            and b.cevrim == b.komut_sayisi + 4 + b.bekleme + b.bosaltma + b.ek_cevrim)
kontrol("sıralama: satır nöronlu < dört çarpımlı < standart",
        O["noron"]["cevrim"] < O["hibrit"]["cevrim"] < O["risc"]["cevrim"])

# ------------------------------------------------------------------ 2. kurallar
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
bolum = {c["id"]: c["bolum"] for c in cag}
tum = dogrulama_vektorleri(10_000)
kontrol(f"ölçüm yalnızca doğrulama bölümünü kullanıyor ({len(tum)} çağrı; test bölümü 0)",
        all(bolum[i] == "dogrulama" for i, _ in tum))
metin = (KOK / "program" / "siniflandir_noron.asm").read_text(encoding="utf-8")
bozuk = metin.replace("        add  a0, a0, t4", "        nop")          # sapma unutuldu
k.programlar["bozuk"] = cevir(bozuk, k.ks)
try:
    olc(k, CAG[:2], "bozuk")
    durdu = False
except AssertionError:
    durdu = True
kontrol("yanlış sonuç veren program ölçümü durduruyor", bozuk != metin and durdu)

# ------------------------------------------------------------------ 3. senaryoların kısayolu
kontrol("aynı vektör her seferinde aynı çevrimi veriyor (deterministik)",
        all(k.calistir(m, CAG[i][1])["cevrim"] == k.calistir(m, CAG[i][1])["cevrim"] for m in PROGRAM_ADI for i in range(3)))
sc = dogrulama_cagrilari()
kontrol(f"senaryolar yalnızca doğrulama bölümünden çekiliyor ({len(sc)} çağrı)",
        len(sc) == 200 and all(bolum[c["id"]] == "dogrulama" for c in sc))
