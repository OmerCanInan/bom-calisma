"""Uçtan uca yük testi (Adım 11): açık servise N çağrı, tek tek.

KULLANIM:
  1. terminal:  uv run python -m bom_calisma.servis          ← "hazir" olana kadar bekle, açık bırak
  2. terminal:  uv run python tests/yuk_testi.py              ← 10.000 çağrı, afet senaryosu, noron (~1 saat)
                uv run python tests/yuk_testi.py --n 200      ← kısa deneme (~1–2 dk)
                seçenekler: --senaryo normal|afet   --mimari noron|hibrit|risc|python
  Ctrl+C ile durdurulursa o ana kadarki sonuçlar yine kaydedilir.

Ne yapar: Çağrıları yuk_senaryolari.py ile AYNI şekilde seçer (doğrulama bölümü, tohum 112, afette KIRMIZI ×4),
her birini POST /siniflandir ile gönderir ve şunları ölçer:
  - istemcinin gördüğü süre (gönder → cevap), p50 / p95 / p99 / en çok
  - servisin Server-Timing başlığındaki aşamalar: bekleme, bge-m3, dönüşüm (PCA + int8), simülatör
  - doğruluk (beklenen etiketlerle): tür, renk, kaçan KIRMIZI
  - toplam çevrim → yuk_senaryolari.py'nin aynı senaryo için hesapladığı toplamla karşılaştırma

Gizlilik: Sonuç dosyasına metin yazılmaz; yalnızca çağrı kimliği, süreler ve sonuç.
Çıktı: sonuclar/yuk_testi_<senaryo>_<mimari>.json
"""

import argparse
import json
import random
import statistics
import sys
import time
from pathlib import Path

import httpx

KOK = Path(__file__).resolve().parents[1]
ADRES = "http://127.0.0.1:8100"
TOHUM = 112
SENARYO = {"normal": 1, "afet": 4}          # KIRMIZI ağırlığı (yuk_senaryolari.py ile aynı)


def seviye(risk: int) -> str:
    return "KIRMIZI" if risk >= 75 else "TURUNCU" if risk >= 45 else "SARI"


def yuzdelik(liste, p):
    s = sorted(liste)
    return s[min(len(s) - 1, int(round(p / 100 * (len(s) - 1))))]


def zamanlama(baslik: str) -> dict:
    # "bekleme;dur=0.01, bge;dur=310.2, …" → {"bekleme": 0.01, "bge": 310.2, …}
    d = {}
    for parca in (baslik or "").split(","):
        if ";dur=" in parca:
            ad, sure = parca.strip().split(";dur=")
            d[ad] = float(sure)
    return d


def main() -> None:
    ap = argparse.ArgumentParser(description="Uçtan uca yük testi")
    ap.add_argument("--n", type=int, default=10_000)
    ap.add_argument("--senaryo", choices=list(SENARYO), default="afet")
    ap.add_argument("--mimari", choices=["noron", "hibrit", "risc", "python"], default="noron")
    arg = ap.parse_args()

    try:
        durum = httpx.get(f"{ADRES}/saglik", timeout=2.0).json()["durum"]
    except httpx.HTTPError:
        sys.exit(f"Servis açık değil. Önce başka bir terminalde: uv run python -m bom_calisma.servis")
    if durum != "hazir":
        sys.exit(f"Servis henüz hazır değil (durum: {durum}). Birkaç saniye sonra yeniden dene.")

    cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
    dog = [c for c in cag if c["bolum"] == "dogrulama"]          # test bölümü KULLANILMAZ
    agirlik = [SENARYO[arg.senaryo] if c["beklenen"]["seviye"] == "KIRMIZI" else 1 for c in dog]
    secilen = random.Random(TOHUM).choices(dog, weights=agirlik, k=arg.n)

    print(f"Yük testi · {arg.n:,} çağrı · senaryo {arg.senaryo} · mimari {arg.mimari} · {ADRES}")
    kayit, hatalar = [], 0
    ist = httpx.Client(base_url=ADRES, timeout=30.0)
    bas = time.time()
    try:
        for i, c in enumerate(secilen, 1):
            t0 = time.perf_counter()
            r = ist.post("/siniflandir", json={"cagri_id": f"Y{i:05d}", "metin": c["metin"], "mimari": arg.mimari})
            sure = 1000 * (time.perf_counter() - t0)
            y = r.json()
            if r.status_code != 200 or y.get("durum") != "tamam":
                hatalar += 1
                continue
            kayit.append({"id": c["id"], "sure_ms": sure, **zamanlama(r.headers.get("server-timing")),
                          "olay_turu": y["olay_turu"], "puan": y["anlam_puani"], "cevrim": y["cevrim_sayisi"],
                          "hesaplayan": y["hesaplayan"]})
            if i % 250 == 0 or i == arg.n:
                gecen = time.time() - bas
                kalan = gecen / i * (arg.n - i)
                print(f"  {i:>6,} / {arg.n:,}  ort {statistics.mean(k['sure_ms'] for k in kayit):6.0f} ms  "
                      f"geçen {gecen / 60:5.1f} dk  kalan ~{kalan / 60:5.1f} dk", flush=True)
    except KeyboardInterrupt:
        print("\n  durduruldu — o ana kadarki sonuçlar kaydediliyor")
    toplam_sn = time.time() - bas
    ist.close()
    if not kayit:
        sys.exit("Hiç başarılı çağrı yok.")

    # ---------------- özet
    beklenen = {c["id"]: c["beklenen"] for c in dog}
    n = len(kayit)
    sureler = [k["sure_ms"] for k in kayit]
    tur = [(k["olay_turu"] == beklenen[k["id"]]["olay_turu"]) for k in kayit if beklenen[k["id"]]["olay_turu"]]
    renk = sum(seviye(k["puan"]) == beklenen[k["id"]]["seviye"] for k in kayit)
    kirmizi = [k for k in kayit if beklenen[k["id"]]["seviye"] == "KIRMIZI"]
    kacan = sum(seviye(k["puan"]) != "KIRMIZI" for k in kirmizi)
    asama = {a: statistics.mean(k.get(a, 0.0) for k in kayit) for a in ("bekleme", "bge", "donusum", "sim")}
    sim_sayi = sum(k["hesaplayan"] == "simulator" for k in kayit)
    toplam_cevrim = sum(k["cevrim"] or 0 for k in kayit)

    print(f"\n━━ SONUÇ · {n:,} başarılı çağrı, {hatalar} hata · {toplam_sn / 60:.1f} dk · {n / toplam_sn:.2f} çağrı/sn")
    print(f"   süre (istemci)  ort {statistics.mean(sureler):.0f} ms · p50 {yuzdelik(sureler, 50):.0f} · "
          f"p95 {yuzdelik(sureler, 95):.0f} · p99 {yuzdelik(sureler, 99):.0f} · en çok {max(sureler):.0f} ms "
          f"· 2 sn'yi aşan {sum(s > 2000 for s in sureler)}")
    hesap = sum(asama.values())
    if hesap == 0:
        print("   servis içi aşamalar: YOK — açık servis Server-Timing göndermiyor (eski sürüm).\n"
              "   Servisi kapatıp (Ctrl+C) yeniden başlat: uv run python -m bom_calisma.servis")
    else:
        print("   servis içi aşamalar (ortalama):")
        for a, ad in (("bge", "bge-m3 (metin → 1024 sayı)"), ("donusum", "PCA + int8 (1024 → 128)"),
                      ("sim", "simülatör (assembly programı)"), ("bekleme", "sıra bekleme")):
            print(f"     {ad:<32}{asama[a]:8.1f} ms   %{100 * asama[a] / hesap:5.1f}")
        print(f"     {'ağ + HTTP + JSON (kalan)':<32}{statistics.mean(sureler) - hesap:8.1f} ms")
    print(f"   doğruluk: tür %{100 * sum(tur) / len(tur):.1f} · renk %{100 * renk / n:.1f} · "
          f"kaçan KIRMIZI {kacan} / {len(kirmizi):,}")
    print(f"   hesaplayan simülatör {sim_sayi:,} / {n:,} · toplam çevrim {toplam_cevrim:,}")

    snr = KOK / "sonuclar" / "senaryolar.json"
    if snr.exists() and n == arg.n and arg.mimari in ("risc", "hibrit", "noron"):
        try:
            beklenen_cevrim = json.loads(snr.read_text(encoding="utf-8"))["senaryolar"][arg.senaryo]["mimari"][arg.mimari]["toplam_cevrim"]
            if json.loads(snr.read_text(encoding="utf-8"))["senaryolar"][arg.senaryo]["cagri"] == n:
                print(f"   yuk_senaryolari.py'nin hesabı: {beklenen_cevrim:,} çevrim → "
                      f"{'AYNI ✓' if beklenen_cevrim == toplam_cevrim else f'fark {toplam_cevrim - beklenen_cevrim:+,}'}")
        except KeyError:
            pass

    dosya = KOK / "sonuclar" / f"yuk_testi_{arg.senaryo}_{arg.mimari}.json"
    dosya.parent.mkdir(exist_ok=True)
    dosya.write_text(json.dumps({
        "aciklama": "Uçtan uca yük testi. Metin yazılmaz; yalnızca kimlik, süre (ms) ve sonuç.",
        "senaryo": arg.senaryo, "mimari": arg.mimari, "istenen": arg.n, "basarili": n, "hata": hatalar,
        "toplam_sn": toplam_sn, "cagri_sn": n / toplam_sn,
        "sure_ms": {"ort": statistics.mean(sureler), "p50": yuzdelik(sureler, 50), "p95": yuzdelik(sureler, 95),
                    "p99": yuzdelik(sureler, 99), "en_cok": max(sureler)},
        "asama_ort_ms": asama, "tur_dogrulugu": sum(tur) / len(tur), "renk_uyumu": renk / n,
        "kirmizi": len(kirmizi), "kacan_kirmizi": kacan, "toplam_cevrim": toplam_cevrim,
        "cagrilar": kayit}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nkaydedildi: {dosya.relative_to(KOK)}")


if __name__ == "__main__":
    main()
