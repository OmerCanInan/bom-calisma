"""Adım 2 testleri: eğitilmiş sınıflandırıcı (AI-6).

Çalıştırma (proje klasöründe; önce hazirlik/siniflandirici_egit.py çalışmış olmalı):
  uv run python tests/test_egitilmis_model.py

ÖNEMLİ: Bu test hiçbir sonucu hazır bir dosyadan okumaz. Her şeyi ham veriden ve modelin
kendisinden (siniflandirici.npz) KENDİSİ hesaplar. Böylece eğitim betiği (ya da onu yazan
biri / bir yapay zekâ) yanlış bir sonuç beyan etse bile test buna güvenmez.

Bütün ölçümler "dogrulama" bölümündedir; "test" bölümü en sona saklanır.
"""

import json
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from bom_calisma.python_siniflandirici import Donusturucu, Model, siniflandir  # noqa: E402

TABAN = 0.762      # en yakın örnek yöntemi (14 Aralık ölçümü)
HEDEF = 0.80
KRITIK_ESIK = 75    # kritik çağrının puanı bunun altındaysa kaçırılmış sayılır (belge 3.3.1)


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


def renk(puan):
    return "KIRMIZI" if puan >= 75 else "TURUNCU" if puan >= 45 else "SARI"


# ------------------------------------------------------------------ model
model = Model.yukle()
kontrol("model AI-6, 18 x 128 int8 ağırlık, 18 int32 sapma",
        model.kaynak == "AI-6" and model.agirlik.shape == (18, 128) and model.agirlik.dtype == np.int8
        and model.sapma.dtype == np.int32)
kontrol("model dosyasında eğitim bilgisi var (tarih, çağrı kümesinin sürümü, ayarlar)",
        {"tarih", "cagri_surumu", "ayarlar"} <= set(model.egitim))

# ------------------------------------------------------------------ ham veriden kendi ölçümümüz
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)[52:]
dog = [i for i, c in enumerate(cag) if c["bolum"] == "dogrulama"]
X8 = Donusturucu.yukle().vektore_cevir(ham[dog])
sonuc = [siniflandir(model, x) for x in X8]
beklenen = [cag[i]["beklenen"] for i in dog]

etiketli = [(s, b) for s, b in zip(sonuc, beklenen) if b["olay_turu"]]
dogruluk = float(np.mean([s["olay_turu"] == b["olay_turu"] for s, b in etiketli]))
kirmizi = [(s, b) for s, b in zip(sonuc, beklenen) if b["seviye"] == "KIRMIZI"]
kacan = [s for s, b in kirmizi if s["anlam_puani"] < KRITIK_ESIK]
renk_uyumu = float(np.mean([renk(s["anlam_puani"]) == b["seviye"] for s, b in zip(sonuc, beklenen)]))

kontrol(f"T6: doğruluk en yakın örnek yönteminden yüksek (%{100 * dogruluk:.1f} > %{100 * TABAN:.1f})",
        dogruluk > TABAN)
kontrol(f"T6: doğruluk hedefi (%{100 * dogruluk:.1f} >= %{100 * HEDEF:.0f})", dogruluk >= HEDEF)
kontrol(f"T7: kaçırılan KIRMIZI çağrı yok ({len(kacan)} / {len(kirmizi)})", len(kacan) == 0)
kontrol(f"puan rengi beklenen renkle uyumlu (%{100 * renk_uyumu:.1f} >= %85)", renk_uyumu >= 0.85)

# "Acil olmayan çağrı" türünün kendi ağırlık satırına benzeyen bir çağrı düşük puan almalı.
# (Bu, VY'deki asılsızlık tahmininden ayrıdır: o, arayan geçmişine de bakar.)
acil_degil = siniflandir(model, model.agirlik[model.turler.index("acil_degil")])
kontrol(f"acil olmayan çağrının puanı düşük ({acil_degil['anlam_puani']} < 15)",
        acil_degil["olay_turu"] == "acil_degil" and acil_degil["anlam_puani"] < 15)

tur = {}
for s, b in etiketli:
    d = tur.setdefault(b["olay_turu"], [0, 0])
    d[0] += 1
    d[1] += s["olay_turu"] == b["olay_turu"]
print("\nTür bazında (doğru / toplam):", ", ".join(f"{t} {v[1]}/{v[0]}" for t, v in tur.items()))
