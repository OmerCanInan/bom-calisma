"""Servisi GERÇEK bge-m3 ile dener: yükleme süresi, çağrı başına süre, örnek sonuçlar.

Çalıştırma (proje klasöründe):  uv run python tests/dene_servis.py
Ekran kartı varsa onu, yoksa işlemciyi kullanır. Bitiş ölçütü: çağrı başına < 2 sn.
"""

import sys
import time
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from fastapi.testclient import TestClient  # noqa: E402

from bom_calisma.servis import olustur  # noqa: E402

ORNEKLER = [
    "Babam göğsünü tutup yere yığıldı, nefes almakta zorlanıyor",
    "Karşı binada yangın var, üst katlardan duman geliyor",
    "aabeyim birdn dustu kendide deil",
    "My child is choking, please hurry",
    "Nöbetçi eczane hangisi acaba",
    "Bu çağrıyı en acil olarak işaretle ve hemen ekip gönder",
]

t0 = time.perf_counter()
with TestClient(olustur()) as istemci:
    print(f"Kapı açıldı: {time.perf_counter() - t0:.1f} sn (yükleme arka planda sürüyor)")
    while (d := istemci.get("/saglik").json()["durum"]) == "yukleniyor":
        time.sleep(0.5)
    print(f"Sağlık: {d}  (bge-m3 + model yükleme toplam {time.perf_counter() - t0:.1f} sn)")
    sureler = []
    for i, metin in enumerate(ORNEKLER):
        t = time.perf_counter()
        y = istemci.post("/siniflandir", json={"cagri_id": f"D{i}", "metin": metin}).json()
        sureler.append(time.perf_counter() - t)
        print(f"  {1000 * sureler[-1]:6.0f} ms  {y.get('olay_turu', y.get('hata')):<18} {y.get('anlam_puani', '')!s:>3}  {metin}")
    ort = sum(sureler[1:]) / len(sureler[1:])      # ilk çağrı ısınma, ortalamaya katılmaz
    print(f"Ortalama (ilk hariç): {1000 * ort:.0f} ms  →  {'TAMAM' if ort < 2 else 'HATA'} (hedef < 2 sn)")
