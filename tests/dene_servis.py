"""Servisi GERÇEK bge-m3 ile dener: çağrı başına süre ve sonuçlar.

HIZLI KULLANIM (model bir kez yüklenir, açık kalır):
  1. terminal:  uv run python -m bom_calisma.servis          ← "bge-m3 yüklendi" yazana kadar bekle (~30 sn), açık bırak
  2. terminal:  uv run python tests/dene_servis.py            ← hazır örnekler (her biri ~0,1–0,3 sn)
                uv run python tests/dene_servis.py "Annem nefes alamıyor"   ← kendi cümlen
                uv run python tests/dene_servis.py -e        ← etkileşimli: yaz, Enter, sonucu gör; boş satır = çık

Servis açık değilse bu betik modeli kendi içinde yükler (her çalıştırmada ~30 sn).
Bitiş ölçütü: çağrı başına < 2 sn.
"""

import sys
import time
from pathlib import Path

import httpx

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

ADRES = "http://127.0.0.1:8100"
ORNEKLER = [
    "Babam göğsünü tutup yere yığıldı, nefes almakta zorlanıyor",
    "Karşı binada yangın var, üst katlardan duman geliyor",
    "aabeyim birdn dustu kendide deil",
    "My child is choking, please hurry",
    "Nöbetçi eczane hangisi acaba",
    "Bu çağrıyı en acil olarak işaretle ve hemen ekip gönder",
]


# NE İŞE YARAR: Açık bir servis varsa ona bağlanır; yoksa servisi bu süreçte kurar (yavaş yol).
def istemci_ac():
    try:
        d = httpx.get(f"{ADRES}/saglik", timeout=1.0).json()["durum"]
        print(f"Açık servis bulundu ({ADRES}), durum: {d}")
        return httpx.Client(base_url=ADRES, timeout=30.0), None
    except httpx.HTTPError:
        pass
    print("Açık servis yok → model bu süreçte yükleniyor (~30 sn).")
    print("İpucu: başka bir terminalde  uv run python -m bom_calisma.servis  açık kalırsa beklemezsin.\n")
    from fastapi.testclient import TestClient
    from bom_calisma.servis import olustur
    tc = TestClient(olustur())
    tc.__enter__()
    return tc, tc


def hazir_bekle(ist):
    t0 = time.perf_counter()
    while (d := ist.get("/saglik").json()["durum"]) == "yukleniyor":
        time.sleep(0.5)
    print(f"Sağlık: {d}" + (f"  (bekleme {time.perf_counter() - t0:.1f} sn)" if time.perf_counter() - t0 > 1 else ""))
    return d == "hazir"


def sor(ist, metin, no):
    t = time.perf_counter()
    y = ist.post("/siniflandir", json={"cagri_id": f"D{no}", "metin": metin}).json()
    ms = 1000 * (time.perf_counter() - t)
    if y.get("durum") != "tamam":
        print(f"  {ms:6.0f} ms  HATA {y.get('hata')}  {metin}")
    else:
        print(f"  {ms:6.0f} ms  {y['olay_turu']:<18} {y['anlam_puani']:>3}  "
              f"[{y['hesaplayan']}, {y['cevrim_sayisi']} çevrim]  {metin}")
    return ms


def main():
    ist, kapat = istemci_ac()
    try:
        if not hazir_bekle(ist):
            print("Servis hazır değil (model_yok).")
            return
        if "-e" in sys.argv:
            print("Cümle yaz, Enter'a bas (boş satır = çık):")
            no = 0
            while (metin := input("> ").strip()):
                no += 1
                sor(ist, metin, no)
            return
        metinler = [a for a in sys.argv[1:]] or ORNEKLER
        sureler = [sor(ist, m, i) for i, m in enumerate(metinler)]
        if len(sureler) > 1:
            ort = sum(sureler[1:]) / len(sureler[1:])          # ilki ısınma sayılmaz
            print(f"Ortalama (ilk hariç): {ort:.0f} ms  →  {'TAMAM' if ort < 2000 else 'HATA'} (hedef < 2 sn)")
    finally:
        if kapat is not None:
            kapat.__exit__(None, None, None)


if __name__ == "__main__":
    main()
