"""Sınıflandırma testleri: üç assembly programı ve servisin simülatörü kullanması.

Çalıştırma (proje klasöründe):  uv run python tests/test_siniflandirma.py

Kanıtlar:
  1. 25 doğrulama çağrısında üç program (boru hattı) = Python hesabı: 18 skorun hepsi, tür, puan.
     Ağırlık kopyası: çağrılar arasında korunur; atlanırsa ya da eskirse açılış sınaması yakalar.
  2. Tek çevrimli çekirdek de aynı sonucu verir; boru hattında bekleme 0 (sıralama işe yarıyor).
  3. RARS'ta aynı program aynı belleği bırakır (skorlar, kazanan, puan).  (java yoksa ATLANIR)
  4. Servis hesabı simülatöre yaptırır; "python" seçilirse ya da simülatör hata verirse Python hesaplar.
Test bölümü (199 çağrı) kullanılmaz; yalnızca doğrulama bölümü.
"""

import contextlib
import dataclasses
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from fastapi.testclient import TestClient  # noqa: E402

from bom_calisma.python_siniflandirici import Donusturucu, Model, siniflandir  # noqa: E402
from bom_calisma.servis import olustur  # noqa: E402
from bom_calisma.simulator import ayarlar_yukle  # noqa: E402
from bom_calisma.simulator.siniflandirma import PROGRAM_KLASORU, SimulatorSiniflandirici  # noqa: E402

RARS = KOK / "araclar" / "rars1_6.jar"


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


model, d = Model.yukle(), Donusturucu.yukle()
sim = SimulatorSiniflandirici(model)
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
DOG = [(c, d.vektore_cevir(ham[52 + j])) for j, c in enumerate(cag) if c["bolum"] == "dogrulama"][:25]

# ------------------------------------------------------------------ bellek yerleşimi
ay = ayarlar_yukle()
yer = sorted(ay["bellek"]["veri_yerlesimi"].items(), key=lambda kv: kv[1]["adres"])
cakisma = [a for (a, va), (b, vb) in zip(yer, yer[1:]) if va["adres"] + va["bayt"] > vb["adres"]]
liste = ", ".join(f"{a}@{v['adres']}" for a, v in yer)
kontrol(f"veri yerleşimi çakışmıyor ve belleğe sığıyor ({liste})",
        not cakisma and yer[-1][1]["adres"] + yer[-1][1]["bayt"] <= ay["bellek"]["veri_bellegi_bayt"])
kontrol(f"üç program komut belleğine sığıyor ({', '.join(f'{m} {4 * len(p.komutlar)}' for m, p in sim.programlar.items())} bayt)",
        all(4 * len(p.komutlar) <= ay["bellek"]["komut_bellegi_bayt"] for p in sim.programlar.values()))

# ------------------------------------------------------------------ 1. simülatör = Python (25 çağrı), standart program
ayni_skor = ayni_tur = ayni_puan = 0
olcum = []
for c, x in DOG:
    r = siniflandir(model, x)
    s = sim.siniflandir(x, mimari="risc")
    ayni_skor += s["skorlar"] == r["skorlar"]
    ayni_tur += s["olay_turu"] == r["olay_turu"]
    ayni_puan += s["anlam_puani"] == r["anlam_puani"]
    olcum.append(s)
n = len(DOG)
kontrol(f"18 skorun hepsi Python ile birebir aynı ({ayni_skor}/{n} çağrı)", ayni_skor == n)
kontrol(f"olay türü aynı ({ayni_tur}/{n})", ayni_tur == n)
kontrol(f"puan aynı: assembly risk[kazanan] = Python ({ayni_puan}/{n})", ayni_puan == n)

cev = [s["cevrim"] for s in olcum]
kom = [s["komut"] for s in olcum]
kontrol(f"boru hattında bekleme 0 (lb ile mul arasına iki komut konduğu için)", all(s["bekleme"] == 0 for s in olcum))
kontrol("çevrim = komut + 4 + bekleme + boşaltma (her çağrıda)",
        all(s["cevrim"] == s["komut"] + 4 + s["bekleme"] + s["bosaltma"] for s in olcum))
print(f"       çağrı başına: komut {min(kom)}–{max(kom)}, çevrim {min(cev)}–{max(cev)}, "
      f"CPI {np.mean([a / b for a, b in zip(cev, kom)]):.3f}, boşaltma ort. {np.mean([s['bosaltma'] for s in olcum]):.0f}")

for c, x in DOG[:3]:
    t = sim.siniflandir(x, cekirdek="tek", mimari="risc")
    kontrol(f"{c['id']}: tek çevrimli çekirdek de aynı skorlar, çevrim = komut = {t['cevrim']}",
            t["skorlar"] == siniflandir(model, x)["skorlar"] and t["cevrim"] == t["komut"] and t["bekleme"] == 0)

# ------------------------------------------------------------------ üç program: aynı sonuç, farklı süre
ort = {}
for mim in ("risc", "hibrit", "noron"):
    S = [sim.siniflandir(x, mimari=mim) for _, x in DOG]
    ayni = sum(s["skorlar"] == siniflandir(model, x)["skorlar"] and s["olay_turu"] == siniflandir(model, x)["olay_turu"]
               and s["anlam_puani"] == siniflandir(model, x)["anlam_puani"] for s, (_, x) in zip(S, DOG))
    ort[mim] = {k: float(np.mean([s[k] for s in S])) for k in ("cevrim", "komut", "bekleme", "bellek_okuma", "agirlik_okuma")}
    o = ort[mim]
    kontrol(f"{mim:<6}: 18 skor + tür + puan Python ile aynı ({ayni}/{n}); {o['komut']:,.0f} komut, {o['cevrim']:,.0f} çevrim, "
            f"{o['bellek_okuma']:,.0f} veri okuması", ayni == n and o["bekleme"] == 0)
kontrol(f"K5: satır nöronlu program standarttan en az 2 kat hızlı (×{ort['risc']['cevrim'] / ort['noron']['cevrim']:.1f})",
        ort["risc"]["cevrim"] >= 2 * ort["noron"]["cevrim"])
kontrol(f"K6: satır nöronlu program dört çarpımlıdan hızlı (×{ort['hibrit']['cevrim'] / ort['noron']['cevrim']:.1f}), sonuç aynı",
        ort["noron"]["cevrim"] < ort["hibrit"]["cevrim"])
kontrol(f"bellek erişimi: 18 tür × 32 paket ağırlık artık veri belleğinden okunmuyor "
        f"({ort['hibrit']['bellek_okuma']:.0f} → {ort['noron']['bellek_okuma']:.0f})",
        ort["hibrit"]["bellek_okuma"] - ort["noron"]["bellek_okuma"] == 576 == ort["noron"]["agirlik_okuma"])
c, x = DOG[0]
kontrol("satır nöronlu program tek çevrimli işlemcide de aynı skorlar",
        sim.siniflandir(x, cekirdek="tek", mimari="noron")["skorlar"] == siniflandir(model, x)["skorlar"])

# ------------------------------------------------------------------ eşit skor: sırası küçük olan seçilir (belge 3.11)
esit = dataclasses.replace(model, agirlik=model.agirlik.copy(), sapma=model.sapma.copy())
kaz = model.turler.index(siniflandir(model, x)["olay_turu"])
esit.agirlik[2], esit.sapma[2] = esit.agirlik[kaz], esit.sapma[kaz]
esit.agirlik[16], esit.sapma[16] = esit.agirlik[kaz], esit.sapma[kaz]
sim_e = SimulatorSiniflandirici(esit)
kontrol("eşit skorda üç programda da sırası küçük olan tür seçiliyor",
        all(sim_e.siniflandir(x, mimari=m)["olay_turu"] == model.turler[min(2, kaz)] for m in ("risc", "hibrit", "noron")))

# ------------------------------------------------------------------ ağırlık kopyası (belge 3.7.5)
kontrol(f"kopyalama programı açılışta bir kez çalışıyor ({sim.kopyalama_cevrimi:,} çevrim) ve kopya ağırlıklarla aynı",
        bytes(sim.agirlik.bayt[256:2560]) == model.agirlik.tobytes())


class Kopyasiz(SimulatorSiniflandirici):
    def _agirliklari_kopyala(self):
        return 0


try:
    Kopyasiz(model)
    yakalandi = False
except RuntimeError as e:
    yakalandi = "ağırlık kopyası" in str(e)
kontrol("kopyalama bilerek atlanınca açılış sınaması yakalıyor", yakalandi)
eski = sim.agirlik.bayt[300]
sim.agirlik.bayt[300] ^= 1
try:
    sim._kopyayi_sina()
    yakalandi = False
except RuntimeError:
    yakalandi = True
sim.agirlik.bayt[300] = eski
kontrol("kopyada tek bir bit bile farklıysa sınama yakalıyor", yakalandi)

# ------------------------------------------------------------------ 3. RARS
java = shutil.which("java")
if java is None or not RARS.exists():
    print("ATLANDI RARS karşılaştırması (java ya da araclar/rars1_6.jar yok)")
else:
    v = ay["bellek"]["veri_yerlesimi"]
    program_metni = (PROGRAM_KLASORU / "siniflandir_risc.asm").read_text(encoding="utf-8")

    def satirlar(ad, degerler, n=32):
        return "\n".join(f"  {ad} " + ", ".join(map(str, degerler[i:i + n])) for i in range(0, len(degerler), n))

    def rars_programi(x):
        # RARS'ta veri 0'dan başlar (CompactDataAtZero): yerleşimi .space ile birebir kuruyoruz
        p = [".data",
             satirlar(".byte", x.tolist()), f"  .space {v['agirliklar']['adres'] - 128}",
             satirlar(".byte", model.agirlik.flatten().tolist()),
             satirlar(".word", model.sapma.tolist()),
             f"  .space {v['skorlar']['adres'] - v['sapmalar']['adres'] - 72}",
             f"  .space {v['riskler']['adres'] - v['skorlar']['adres']}",
             satirlar(".byte", [int(r) for r in model.riskler]),
             f"  .space {v['sonuc']['adres'] - v['riskler']['adres'] - 18 + 8}",
             program_metni]
        return "\n".join(p)

    def rars_bellek(cikti):
        sayilar = []
        for satir in cikti.splitlines():
            if satir.startswith("Mem["):
                sayilar += [int(s) for s in satir.split("\t")[1:] if s.strip()]
        return sayilar

    with tempfile.TemporaryDirectory() as td:
        for c, x in DOG[:3]:
            f = Path(td) / "p.asm"
            f.write_text(rars_programi(x), encoding="utf-8")
            a, b = v["skorlar"]["adres"], v["sonuc"]["adres"]
            out = subprocess.run([java, "-jar", str(RARS), "nc", "mc", "CompactDataAtZero", "dec",
                                  f"{a:#x}-{a + 68:#x}", f"{b:#x}-{b + 4:#x}", str(f)],
                                 capture_output=True, text=True, timeout=120).stdout
            m = rars_bellek(out)
            s = sim.siniflandir(x, mimari="risc")
            beklenen = s["skorlar"] + [model.turler.index(s["olay_turu"]), s["anlam_puani"]]
            kontrol(f"RARS {c['id']}: 18 skor + kazanan + puan bellekte birebir aynı",
                    m[:18] == s["skorlar"] and m[-2:] == beklenen[-2:] or print("       RARS:", m[:6], "…", out[-300:]))

# ------------------------------------------------------------------ 4. servis
from bom_calisma.simulator import siniflandirma  # noqa: E402

sozluk = {cc["metin"]: ham[52 + j] for j, cc in enumerate(cag)}


def kodlayici(metin):
    return sozluk[metin]


def hazir_bekle(ist):
    for _ in range(300):
        if ist.get("/saglik").json()["durum"] != "yukleniyor":
            return
        time.sleep(0.1)


c0, x0 = next((c, x) for c, x in DOG if c["id"] == "T0059")
with TestClient(olustur(kodlayici=kodlayici)) as ist:
    hazir_bekle(ist)
    y = ist.post("/siniflandir", json={"cagri_id": c0["id"], "metin": c0["metin"]}).json()
    beklenen = sim.siniflandir(x0, mimari="noron")            # sözleşme: varsayılan satır nöronlu program
    kontrol(f"servis (varsayılan = noron): hesaplayan simulator, çevrim {y.get('cevrim_sayisi')}, {y.get('olay_turu')} / {y.get('anlam_puani')}",
            y["hesaplayan"] == "simulator" and y["cevrim_sayisi"] == beklenen["cevrim"]
            and (y["olay_turu"], y["anlam_puani"]) == (beklenen["olay_turu"], beklenen["anlam_puani"]))
    for mim in ("noron", "hibrit", "risc"):
        y = ist.post("/siniflandir", json={"cagri_id": "M", "metin": c0["metin"], "mimari": mim}).json()
        b_mim = sim.siniflandir(x0, mimari=mim)
        kontrol(f"servis: mimari '{mim}' kendi programıyla çalışıyor ({y['cevrim_sayisi']} çevrim)",
                y["hesaplayan"] == "simulator" and y["cevrim_sayisi"] == b_mim["cevrim"]
                and y["anlam_puani"] == beklenen["anlam_puani"])
    y = ist.post("/siniflandir", json={"cagri_id": "R", "metin": c0["metin"], "mimari": "python"}).json()
    kontrol("servis: mimari 'python' → Python hesaplar, çevrim yok",
            y["hesaplayan"] == "python" and y["cevrim_sayisi"] is None and y["anlam_puani"] == beklenen["anlam_puani"])

    t0 = time.perf_counter()
    for c, _ in DOG[:5]:
        ist.post("/siniflandir", json={"cagri_id": c["id"], "metin": c["metin"]})
    ms = 1000 * (time.perf_counter() - t0) / 5
    kontrol(f"servis + simülatör çağrı başına {ms:.0f} ms (bge-m3 hariç; bütçe 2000 ms)", ms < 1000)

    asil = siniflandirma.SimulatorSiniflandirici.siniflandir
    try:
        def bozuk(*_a, **_k):
            raise RuntimeError("simülatör bozuldu")
        siniflandirma.SimulatorSiniflandirici.siniflandir = bozuk
        pencere = io.StringIO()
        with contextlib.redirect_stdout(pencere):
            y = ist.post("/siniflandir", json={"cagri_id": "F", "metin": c0["metin"]}).json()
    finally:
        siniflandirma.SimulatorSiniflandirici.siniflandir = asil
    kontrol("servis: simülatör hata verirse Python hesabına düşüyor (hesaplayan python, cevap yine doğru)",
            y["durum"] == "tamam" and y["hesaplayan"] == "python" and y["anlam_puani"] == beklenen["anlam_puani"])
    kontrol("servis: simülatör hatasının nedeni pencerede yazıyor, çağrı metni yazmıyor",
            "simülatör bozuldu" in pencere.getvalue() and c0["metin"] not in pencere.getvalue())
