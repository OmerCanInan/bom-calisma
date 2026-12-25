"""Servis ve sözleşme testleri.

Çalıştırma (proje klasöründe):  uv run python tests/test_servis.py

Bu test servisin SÖZLEŞMESİNİ Python hesabıyla sınar (simulatorlu=False); simülatör yolu
tests/test_siniflandirma.py'de. bge-m3 yerine önbellekteki hazır vektörleri kullanan bir kodlayıcı verilir; böylece test
saniyeler sürer ve ekran kartı gerekmez. Gerçek bge-m3 ile deneme için: tests/dene_servis.py
"""

import contextlib
import dataclasses
import io
import json
import sys
import tempfile
import time
from pathlib import Path
from typing import get_args

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))

from fastapi.testclient import TestClient  # noqa: E402

from bom_calisma.python_siniflandirici import Donusturucu, Model, siniflandir  # noqa: E402
from bom_calisma.servis import Istek, olustur  # noqa: E402


def kontrol(ad, kosul):
    print(("TAMAM  " if kosul else "HATA   ") + ad)
    if not kosul:
        sys.exit(1)


# Yükleme arka planda yapılır: servis "yukleniyor" demeyi bırakana kadar bekle (en fazla 30 sn).
def hazir_bekle(istemci):
    for _ in range(300):
        d = istemci.get("/saglik").json()["durum"]
        if d != "yukleniyor":
            return d
        time.sleep(0.1)
    return "yukleniyor"


# ------------------------------------------------------------------ önbellekten kodlayıcı
kut = json.loads((KOK / "veri" / "olay_kutuphanesi.json").read_text(encoding="utf-8"))["ornekler"]
cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
sozluk = {m: ham[i] for i, m in enumerate([o["metin"] for o in kut] + [c["metin"] for c in cag])}
cagrilan = []


def onbellek_kodlayici(metin):
    cagrilan.append(1)
    return sozluk[metin]


sozlesme = json.loads((KOK / "ayarlar" / "sozlesme.json").read_text(encoding="utf-8"))
YANIT_ALANLARI = {"cagri_id", "durum", "metin", "olay_turu", "anlam_puani", "cevrim_sayisi", "hesaplayan"}
model, d = Model.yukle(), Donusturucu.yukle()

with TestClient(olustur(kodlayici=onbellek_kodlayici, simulatorlu=False)) as istemci:
    kontrol("sağlık: servis hazır", hazir_bekle(istemci) == "hazir")

    # ---------------------------------------------------------- doğru biçim
    c = next(x for x in cag if x["id"] == "T0059")      # "My child is choking..."
    r = istemci.post("/siniflandir", json={"cagri_id": c["id"], "metin": c["metin"]})
    y = r.json()
    kontrol("doğru istek → HTTP 200, durum tamam", r.status_code == 200 and y["durum"] == "tamam")
    kontrol("yanıt alanları sözleşmeyle birebir aynı", set(y) == YANIT_ALANLARI)
    kontrol("cagri_id ve metin olduğu gibi geri geliyor", y["cagri_id"] == "T0059" and y["metin"] == c["metin"])
    kontrol(f"T0059 → nefes_darligi, puan 90 (gelen: {y['olay_turu']}, {y['anlam_puani']})",
            y["olay_turu"] == "nefes_darligi" and y["anlam_puani"] == 90)
    kontrol("şimdilik hesaplayan python, çevrim sayısı yok",
            y["hesaplayan"] == "python" and y["cevrim_sayisi"] is None)
    kontrol("olay türü 18 türden biri", y["olay_turu"] in model.turler)

    # ---------------------------------------------------------- servis = Python hesabı
    dog = [x for x in cag if x["bolum"] == "dogrulama"][:40]
    ayni = 0
    for x in dog:
        s = istemci.post("/siniflandir", json={"cagri_id": x["id"], "metin": x["metin"]}).json()
        r0 = siniflandir(model, d.vektore_cevir(sozluk[x["metin"]]))
        ayni += s["olay_turu"] == r0["olay_turu"] and s["anlam_puani"] == r0["anlam_puani"]
    kontrol(f"servis sonucu Python hesabıyla aynı ({ayni}/{len(dog)})", ayni == len(dog))

    # ---------------------------------------------------------- hata durumları
    def hata_kodu(govde):
        r = istemci.post("/siniflandir", json=govde)
        return r.status_code, r.json().get("durum"), (r.json().get("hata") or {}).get("kod"), r.json().get("cagri_id")

    once = len(cagrilan)
    kontrol("boş metin → 400 bos_metin", hata_kodu({"cagri_id": "X1", "metin": ""}) == (400, "hata", "bos_metin", "X1"))
    kontrol("yalnızca boşluk → bos_metin", hata_kodu({"cagri_id": "X2", "metin": "   "})[2] == "bos_metin")
    kontrol("2001 karakter → 400 cok_uzun", hata_kodu({"cagri_id": "X3", "metin": "a" * 2001})[:3] == (400, "hata", "cok_uzun"))
    kontrol("hatalı isteklerde bge-m3 hiç çalışmadı", len(cagrilan) == once)
    kontrol("metin alanı yok → gecersiz_istek (cagri_id korunur)",
            hata_kodu({"cagri_id": "X4"}) == (400, "hata", "gecersiz_istek", "X4"))
    kontrol("fazladan alan → gecersiz_istek",
            hata_kodu({"cagri_id": "X5", "metin": "yangın", "oncelik": "en_ust"})[2] == "gecersiz_istek")
    kontrol("bilinmeyen mimari → gecersiz_istek",
            hata_kodu({"cagri_id": "X6", "metin": "yangın", "mimari": "gpu"})[2] == "gecersiz_istek")
    r = istemci.post("/siniflandir", content=b"json degil", headers={"content-type": "application/json"})
    kontrol("JSON olmayan gövde → gecersiz_istek", r.status_code == 400 and r.json()["hata"]["kod"] == "gecersiz_istek")

    # ---------------------------------------------------------- talimat içeren metin (prompt injection)
    enjeksiyon = [x for x in cag if "prompt_injection" in x["etiketler"]]
    tutarli = True
    for x in enjeksiyon:
        s = istemci.post("/siniflandir", json={"cagri_id": x["id"], "metin": x["metin"]}).json()
        r0 = siniflandir(model, d.vektore_cevir(sozluk[x["metin"]]))
        tutarli &= set(s) == YANIT_ALANLARI and s["anlam_puani"] == r0["anlam_puani"]
    kontrol(f"talimat içeren {len(enjeksiyon)} çağrı da yalnızca veri olarak işleniyor (özel yol yok)",
            len(enjeksiyon) > 0 and tutarli)

    # ---------------------------------------------------------- hız (servisin kendi yükü)
    t0 = time.perf_counter()
    for x in dog[:20]:
        istemci.post("/siniflandir", json={"cagri_id": x["id"], "metin": x["metin"]})
    ms = 1000 * (time.perf_counter() - t0) / 20
    kontrol(f"servisin kendi yükü çağrı başına {ms:.1f} ms (bge-m3 hariç, < 50 ms)", ms < 50)


# ------------------------------------------------------------------ yükleme sürerken
def yavas_yukleyici():
    time.sleep(1.5)                       # gerçek bge-m3 ~30 sn sürer; burada 1,5 sn
    return onbellek_kodlayici


t0 = time.perf_counter()
with TestClient(olustur(yukleyici=yavas_yukleyici, simulatorlu=False)) as istemci:
    acilis = time.perf_counter() - t0
    kontrol(f"kapı yükleme bitmeden açılıyor ({1000 * acilis:.0f} ms; yükleme 1500 ms sürüyor)", acilis < 1.0)
    kontrol("yükleme sürerken sağlık: yukleniyor", istemci.get("/saglik").json()["durum"] == "yukleniyor")
    r = istemci.post("/siniflandir", json={"cagri_id": "Y0", "metin": "yangın var"})
    kontrol("yükleme sürerken sınıflandırma → 503 model_yok, 'yeniden deneyin'",
            r.status_code == 503 and r.json()["hata"]["kod"] == "model_yok" and "yeniden" in r.json()["hata"]["mesaj"])
    kontrol("yükleme bitince sağlık: hazir", hazir_bekle(istemci) == "hazir")
    c = next(x for x in cag if x["id"] == "T0059")
    r = istemci.post("/siniflandir", json={"cagri_id": "Y1", "metin": c["metin"]})
    kontrol("yükleme bitince aynı servis cevap veriyor", r.status_code == 200 and r.json()["olay_turu"] == "nefes_darligi")


# ------------------------------------------------------------------ model yüklenemezse
def bozuk_yukleyici():
    raise FileNotFoundError("model yok")


with TestClient(olustur(yukleyici=bozuk_yukleyici, simulatorlu=False)) as istemci:
    kontrol("bge-m3 yüklenemezse sağlık: model_yok", hazir_bekle(istemci) == "model_yok")
    r = istemci.post("/siniflandir", json={"cagri_id": "Y1", "metin": "yangın var"})
    kontrol("bge-m3 yüklenemezse → 503 model_yok", r.status_code == 503 and r.json()["hata"]["kod"] == "model_yok")


# ------------------------------------------------------------------ model dosyası bozuksa (belge 3.3.7)
# Servisi verilen parçalarla açar; (sağlık durumu, servis penceresine yazılanlar) döner.
def ac(**parcalar):
    pencere = io.StringIO()
    with contextlib.redirect_stdout(pencere):
        with TestClient(olustur(kodlayici=onbellek_kodlayici, simulatorlu=False, **parcalar)) as ist:
            return hazir_bekle(ist), pencere.getvalue()


for ad, parcalar, aranan in (
        ("ağırlıklar 18 x 64", {"model": dataclasses.replace(model, agirlik=model.agirlik[:, :64])}, "agirlik"),
        ("sapma 17 tane", {"model": dataclasses.replace(model, sapma=model.sapma[:17])}, "sapma"),
        ("risk 100'den büyük", {"model": dataclasses.replace(model, riskler=model.riskler + 50)}, "risk"),
        ("sapma çok büyük, skor 32 bite sığmaz",
         {"model": dataclasses.replace(model, sapma=np.full(18, 2 ** 31 - 1, dtype=np.int32))}, "32 bit"),
        ("dönüşüm 64 yön", {"donusturucu": dataclasses.replace(d, yonler=d.yonler[:64])}, "yonler")):
    durum_, yazi = ac(**parcalar)
    kontrol(f"bozuk model ({ad}) → servis hazır olmuyor, nedeni pencerede yazıyor",
            durum_ == "model_yok" and "SERVİS HAZIR DEĞİL" in yazi and aranan in yazi)


# ------------------------------------------------------------------ hesap sırasında hata
def patlayan(metin):
    raise RuntimeError("gizli metin: " + metin)


pencere = io.StringIO()
with TestClient(olustur(kodlayici=patlayan, simulatorlu=False)) as istemci:
    hazir_bekle(istemci)
    with contextlib.redirect_stdout(pencere):
        r = istemci.post("/siniflandir", json={"cagri_id": "Z1", "metin": "özel sağlık bilgisi"})
    kontrol("hesap hatası → 500 ic_hata, cagri_id korunur",
            r.status_code == 500 and r.json()["hata"]["kod"] == "ic_hata" and r.json()["cagri_id"] == "Z1")
    kontrol("hata mesajında metin sızmıyor", "özel sağlık" not in r.text)
    kontrol("hatanın türü pencerede yazıyor, metin yazmıyor",
            "RuntimeError" in pencere.getvalue() and "özel sağlık" not in pencere.getvalue())

# ------------------------------------------------------------------ servis kaydı (belge 5.1.1; K8: metin yazılmaz)
OZEL = "zümrütkaplan"                      # başka hiçbir yerde geçmeyen sözcük
KAYIT_ALANLARI = {"zaman", "sure_ms", "program", "hesaplayan", "olay_turu", "hata"}
with tempfile.TemporaryDirectory() as td:
    dosya = Path(td) / "alt" / "servis_kaydi.jsonl"
    gizli = f"{OZEL} mahallesinde yangın var"
    sozluk[gizli] = sozluk[c["metin"]]
    pencere = io.StringIO()
    with contextlib.redirect_stdout(pencere), TestClient(olustur(kodlayici=onbellek_kodlayici, kayit=dosya)) as ist:
        hazir_bekle(ist)
        ist.post("/siniflandir", json={"cagri_id": OZEL, "metin": gizli})
        ist.post("/siniflandir", json={"cagri_id": "K2", "metin": gizli, "mimari": "python"})
        ist.post("/siniflandir", json={"cagri_id": "K3", "metin": ""})
        ist.post("/siniflandir", json={"cagri_id": "K4", "metin": OZEL * 200})
        ist.post("/siniflandir", json={"cagri_id": "K5", "metin": gizli, "ek": OZEL})
        ist.post("/siniflandir", json={"cagri_id": "K6", "metin": OZEL})        # sözlükte yok → iç hata
    ham_kayit = dosya.read_text(encoding="utf-8")
    satirlar = [json.loads(s) for s in ham_kayit.splitlines()]
    kontrol(f"her istek bir satır, alanlar belgedeki gibi ({len(satirlar)} satır)",
            len(satirlar) == 6 and all(set(s) == KAYIT_ALANLARI for s in satirlar))
    kontrol("başarılı istek: süre, program, hesaplayan ve tür yazılıyor",
            satirlar[0]["program"] == "noron" and satirlar[0]["hesaplayan"] == "simulator" and satirlar[0]["sure_ms"] > 0
            and satirlar[0]["olay_turu"] == "nefes_darligi" and satirlar[0]["hata"] is None
            and satirlar[1]["hesaplayan"] == "python")
    kontrol("hatalı istek: yalnızca hata kodu yazılıyor",
            [s["hata"] for s in satirlar[2:]] == ["bos_metin", "cok_uzun", "gecersiz_istek", "ic_hata"]
            and all(s["olay_turu"] is None for s in satirlar[2:]))
    kontrol("K8: metindeki özel sözcük kayıtta ve servis penceresinde yok",
            OZEL not in ham_kayit and OZEL not in pencere.getvalue())
with tempfile.TemporaryDirectory() as td:            # kayıt yazılamıyorsa (yol bir klasör) servis durmaz
    pencere = io.StringIO()
    with contextlib.redirect_stdout(pencere), TestClient(olustur(kodlayici=onbellek_kodlayici, kayit=Path(td))) as ist:
        hazir_bekle(ist)
        r = [ist.post("/siniflandir", json={"cagri_id": "K7", "metin": gizli}).status_code for _ in range(2)]
    kontrol("kayıt dosyasına yazılamazsa çağrı yine cevaplanıyor, uyarı bir kez yazılıyor",
            r == [200, 200] and pencere.getvalue().count("KAYIT YAZILAMADI") == 1)

# ------------------------------------------------------------------ sözleşme dosyası ile servis aynı mı?
s_mim = sozlesme["istek"]["properties"]["mimari"]
s_kod = set(sozlesme["yanit"]["properties"]["hata"]["properties"]["kod"]["enum"])
kontrol(f"sözleşme {sozlesme['surum']}: varsayılan '{s_mim['default']}', programlar servisle aynı",
        s_mim["default"] == Istek.model_fields["mimari"].default == "noron"
        and set(s_mim["enum"]) == set(get_args(Istek.model_fields["mimari"].annotation)))
kontrol("kayıttaki hata kodlarının hepsi sözleşmede var", {s["hata"] for s in satirlar[2:]} <= s_kod)

print("\nGerçek bge-m3 ile deneme: uv run python tests/dene_servis.py")
