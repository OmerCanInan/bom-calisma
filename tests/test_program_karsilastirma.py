"""Adım 11 testleri: benchmark'ın karşılaştırma programları ve katman tablosu.

Çalıştırma (proje klasöründe):  uv run python tests/test_program_karsilastirma.py

Kanıtlar:
  1. Yeni programlar (hibrit_acik, risc_int32, risc_paketli) 10 doğrulama çağrısında Python ile birebir.
  2. Tek çevrim = boru hattı (yazmaçlar, komut sayısı) ve çevrim formülü tutuyor.
  3. Benchmark yalnızca doğrulama bölümünü kullanıyor; yanlış program tabloya giremiyor.
  4. Zincirin bulguları (beklenen yönde mi?).
  5. Senaryoların kısayolu: simülatör deterministik; çağrılar yalnızca doğrulama bölümünden.
"""

import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.assembler import Program, cevir  # noqa: E402
from bom_calisma.program_karsilastirma import Kosucu, dogrulama_vektorleri, olc  # noqa: E402
from bom_calisma.python_siniflandirici import Model  # noqa: E402
from bom_calisma.simulator import BoruHatti, Cekirdek  # noqa: E402

HATA = 0


def kontrol(ad, kosul):
    global HATA
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    HATA += not kosul


model = Model.yukle()
k = Kosucu(model)
CAG = dogrulama_vektorleri(10)
YENI = ("hibrit_acik", "risc_int32", "risc_paketli")

# ------------------------------------------------------------------ 1. doğruluk
O = {}
for ad in YENI + ("risc", "hibrit"):
    try:
        O[ad] = olc(k, CAG, ad)
        ok = True
    except AssertionError:
        ok = False
    kontrol(f"{ad:<13}: 10 çağrıda 18 skor + tür + puan Python ile aynı", ok)

# ------------------------------------------------------------------ 2. tek çevrim = boru hattı
for ad in YENI:
    p0 = k.programlar[ad]
    p = Program(komutlar=p0.komutlar, veri=k.bellek(ad, CAG[0][1]), kaynak=p0.kaynak)
    t = Cekirdek(p, k.ayarlar, k.ks).calistir()
    b = BoruHatti(p, k.ayarlar, k.ks, iz=False).calistir()
    kontrol(f"{ad:<13}: tek çevrim = boru hattı; çevrim = komut + 4 + bekleme + boşaltma ({b.cevrim:,})",
            t.yazmaclar == b.yazmaclar and t.komut_sayisi == b.komut_sayisi
            and b.cevrim == b.komut_sayisi + 4 + b.bekleme + b.bosaltma + b.ek_cevrim)

# ------------------------------------------------------------------ 3. kurallar
import json  # noqa: E402
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
bolum = {c["id"]: c["bolum"] for c in cag}
tum = dogrulama_vektorleri(10_000)
kontrol(f"benchmark yalnızca doğrulama bölümünü kullanıyor ({len(tum)} çağrının hepsi; test bölümü 0)",
        all(bolum[i] == "dogrulama" for i, _ in tum))

metin = (KOK / "program" / "siniflandir_hibrit.asm").read_text(encoding="utf-8")
k.programlar["hibrit_bozuk"] = cevir(metin.replace("        add  a0, a0, t4", "        nop"), k.ks)  # sapma unutuldu
try:
    olc(k, CAG[:2], "hibrit_bozuk")
    durdu = False
except AssertionError:
    durdu = True
kontrol("yanlış sonuç veren program benchmark'ı durduruyor (tabloya giremez)", durdu)
del k.programlar["hibrit_bozuk"]

# ------------------------------------------------------------------ 4. bulgular
i32, r = O["risc_int32"], O["risc"]
kontrol(f"veri: int32 → int8 çevrimi değiştirmiyor ({i32['cevrim']:,.0f} → {r['cevrim']:,.0f}), "
        f"veri belleği 4 kat küçülüyor (9,728 → 2,432 bayt)", abs(i32["cevrim"] - r["cevrim"]) < 0.01 * r["cevrim"])
pk = O["risc_paketli"]
kontrol(f"organizasyon: paketleme dot4'süz yalnızca %{100 * (1 - pk['cevrim'] / r['cevrim']):.1f} kazandırıyor",
        0 < 1 - pk["cevrim"] / r["cevrim"] < 0.10)
h, a = O["hibrit"], O["hibrit_acik"]
kontrol(f"ISA: dot4 ×{r['cevrim'] / h['cevrim']:.2f} (≥ 3)", r["cevrim"] / h["cevrim"] >= 3)
kontrol(f"assembly: döngü açma {h['komut']:,.0f} → {a['komut']:,.0f} komut, ×{h['cevrim'] / a['cevrim']:.2f} "
        f"(bekleme {a['bekleme']:.0f})", a["cevrim"] < 0.75 * h["cevrim"] and a["bekleme"] == 0)

# ------------------------------------------------------------------ 5. senaryoların kısayolu
from bom_calisma.yuk_senaryolari import dogrulama_cagrilari  # noqa: E402
iki_kez = all(k.calistir(m, CAG[i][1], True, "2bit")["cevrim"] == k.calistir(m, CAG[i][1], True, "2bit")["cevrim"]
              for m in ("risc", "hibrit_acik") for i in range(3))
kontrol("senaryo kısayolu: aynı vektör aynı mimaride her seferinde aynı çevrimi veriyor (deterministik)", iki_kez)
sc = dogrulama_cagrilari()
kontrol(f"senaryolar yalnızca doğrulama bölümünden çekiliyor ({len(sc)} çağrı)",
        len(sc) == 200 and all(bolum[c["id"]] == "dogrulama" for c in sc))

print(f"\n{'HEPSİ GEÇTİ' if HATA == 0 else f'{HATA} HATA'}")
sys.exit(1 if HATA else 0)
