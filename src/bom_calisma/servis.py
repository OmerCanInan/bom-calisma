"""BOM servisi: VY'nin çağrı metnini gönderdiği pencere.

Akıştaki yeri:
  VY ──POST /siniflandir──► [servis] → bge-m3 → Donusturucu → siniflandir → [servis] ──► VY

Çalıştırma (proje klasöründe):
  uv run python -m bom_calisma.servis
  → http://127.0.0.1:8100  (yalnızca bu bilgisayardan erişilir)

Sözleşme: ayarlar/sozlesme.json  (istek, yanıt, hata kodları; VY ile ortak)

Kurallar:
  - bge-m3 servis açılırken BİR KEZ, arka planda yüklenir (~30 sn; bu sürede /saglik "yukleniyor"
    der, sınıflandırma 503 döner). Sonra her çağrı ~0,1 sn.
  - Metin saklanmaz ve kayda yazılmaz (KVKK). Hatalar servis penceresine metinsiz yazılır.
  - Her istek için süre, program, hesabın yeri, tür ve hata kodu kayit/servis_kaydi.jsonl'a eklenir.
  - Model ya da dönüşüm dosyasının boyutları yanlışsa ya da satır nöronunun ağırlık kopyası
    sınamayı geçmezse servis hazır olmaz.
  - Metin yalnızca vektöre çevrilir; içindeki talimatlar hiçbir şeyi değiştiremez.
  - Hesabı simülatör yapar: istenen mimarinin programı (program/siniflandir_<mimari>.asm), 5 aşamalı
    boru hattında (hesaplayan: "simulator", cevrim_sayisi dolu). Varsayılan "noron".
    mimari "python" ise ya da simülatör hata verirse Python hesaplar.
"""

import os
import threading
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Callable, Literal, Optional

import numpy as np
from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict

from .python_siniflandirici import Donusturucu, Model, siniflandir
from .servis_kaydi import ServisKaydi
from .simulator.siniflandirma import SimulatorSiniflandirici

KOK = Path(__file__).resolve().parents[2]
EN_UZUN_METIN = 2000
KAYIT_DOSYASI = KOK / "kayit" / "servis_kaydi.jsonl"
ADRES, KAPI = "127.0.0.1", 8100

# Kodlayıcı: metni 1024 sayılık vektöre çeviren fonksiyon. Gerçekte bge-m3; testte önbellek.
Kodlayici = Callable[[str], np.ndarray]


# ------------------------------------------------------------------ istek biçimi
# NE İŞE YARAR: VY'den gelen isteğin biçimi; fazladan alan gelirse reddedilir (sözleşme).
# KULLANAN: siniflandir_istegi.
class Istek(BaseModel):
    model_config = ConfigDict(extra="forbid")
    cagri_id: str
    metin: str
    mimari: Literal["noron", "hibrit", "risc", "python"] = "noron"


# NE İŞE YARAR: Sözleşmedeki hata cevabını tek yerden üretir (her hatada aynı biçim).
# KULLANAN: bütün hata yolları.
def hata(cagri_id: Optional[str], kod: str, mesaj: str, http: int) -> JSONResponse:
    return JSONResponse(status_code=http, content={
        "cagri_id": cagri_id, "durum": "hata", "hata": {"kod": kod, "mesaj": mesaj}})


# ------------------------------------------------------------------ bge-m3
# NE İŞE YARAR: .env'deki ayarları okur (HF_HUB_OFFLINE model yüklenmeden önce ayarlanmalı).
# KULLANAN: bge_m3_yukle.
def env_oku() -> None:
    yol = KOK / ".env"
    if not yol.exists():
        return
    for satir in yol.read_text(encoding="utf-8").splitlines():
        satir = satir.strip()
        if satir and not satir.startswith("#") and "=" in satir:
            anahtar, deger = satir.split("=", 1)
            os.environ.setdefault(anahtar.strip(), deger.strip())


# NE İŞE YARAR: bge-m3'ü bir kez yükler ve "metin → 1024 sayı" fonksiyonunu döndürür.
# KULLANAN: olustur (gerçek çalıştırmada). Testler bunun yerine önbellekten okuyan bir kodlayıcı verir.
def bge_m3_yukle() -> Kodlayici:
    env_oku()
    from sentence_transformers import SentenceTransformer   # ağır kütüphane: yalnızca burada yüklenir
    import torch

    cihaz = "cuda" if torch.cuda.is_available() else "cpu"
    model = SentenceTransformer(os.environ.get("EMBEDDING_MODEL", "BAAI/bge-m3"), device=cihaz)
    model.encode("ısınma", normalize_embeddings=True)   # ilk çağrı yavaştır (~2 sn); açılışta bir kez yapılır
    print(f"bge-m3 yüklendi ve ısındı (cihaz: {cihaz})")

    def kodla(metin: str) -> np.ndarray:
        return model.encode(metin, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
    return kodla


# ------------------------------------------------------------------ uygulama
# NE İŞE YARAR: Servis uygulamasını kurar. Parçalar dışarıdan verilebilir (testler için);
#               verilmezse gerçekleri yüklenir: bge-m3, PCA dosyası, eğitilmiş model, simülatör.
#               simulatorlu=False: yalnızca Python hesabı (tests/test_servis.py sözleşmeyi böyle sınar).
#               kayit: servis kaydının dosyası; None ise kayıt tutulmaz.
# KULLANAN: main, tests/test_servis.py
def olustur(kodlayici: Optional[Kodlayici] = None,
            donusturucu: Optional[Donusturucu] = None,
            model: Optional[Model] = None,
            yukleyici: Optional[Callable[[], Kodlayici]] = None,
            simulatorlu: bool = True,
            kayit: Optional[Path] = None) -> FastAPI:
    defter = ServisKaydi(kayit)
    durum = {"hazir": False, "sorun": None}
    parca = {"kodlayici": kodlayici, "donusturucu": donusturucu, "model": model, "sim": None}
    kilit = threading.Lock()   # bge-m3 aynı anda tek çağrıyla çalışsın

    def yukle():
        try:
            if parca["donusturucu"] is None:
                parca["donusturucu"] = Donusturucu.yukle()
            if parca["model"] is None:
                parca["model"] = Model.yukle()
            parca["donusturucu"].denetle()
            parca["model"].denetle()
            if simulatorlu:
                parca["sim"] = SimulatorSiniflandirici(parca["model"])   # çevirir, ağırlıkları kopyalar, kopyayı sınar
            if parca["kodlayici"] is None:
                parca["kodlayici"] = (yukleyici or bge_m3_yukle)()
            durum["hazir"] = True
        except Exception as e:                       # dosya yok, model indirilemedi vb.
            durum["sorun"] = f"{type(e).__name__}: {e}"
            print(f"SERVİS HAZIR DEĞİL · {durum['sorun']}", flush=True)

    @asynccontextmanager
    async def yasam(_uygulama):
        # Yükleme (~30 sn) ARKA PLANDA: kapı hemen açılır, VY /saglik'ten "yukleniyor" görür.
        # Yükleme bitmeden gelen sınıflandırma isteği 503 alır (yeniden dene).
        threading.Thread(target=yukle, name="model-yukleme", daemon=True).start()
        yield            # servis çalışıyor; kapanırken yapılacak bir şey yok

    uygulama = FastAPI(title="BOM servisi", docs_url=None, redoc_url=None, lifespan=yasam)

    # Eksik / fazla / yanlış türde alan → sözleşmedeki "gecersiz_istek" hatası
    @uygulama.exception_handler(RequestValidationError)
    async def gecersiz(istek: Request, _hata: RequestValidationError):
        try:
            govde = await istek.json()
            cagri_id = govde.get("cagri_id") if isinstance(govde, dict) else None
        except Exception:
            cagri_id = None
        defter.yaz(0.0, None, hata="gecersiz_istek")
        return hata(cagri_id if isinstance(cagri_id, str) else None,
                    "gecersiz_istek", "İstek sözleşmeye uymuyor (alanlar: cagri_id, metin, mimari)", 400)

    # NE İŞE YARAR: VY'nin "servis hazır mı?" diye sorduğu adres.
    @uygulama.get("/saglik")
    def saglik():
        if durum["hazir"]:
            return {"durum": "hazir"}
        return {"durum": "model_yok" if durum["sorun"] else "yukleniyor"}

    # NE İŞE YARAR: Asıl iş: metin → olay türü + anlam puanı.
    @uygulama.post("/siniflandir")
    def siniflandir_istegi(istek: Istek, yanit: Response):
        t0 = time.perf_counter()

        def reddet(kod: str, mesaj: str, http: int) -> JSONResponse:
            defter.yaz(1000 * (time.perf_counter() - t0), istek.mimari, hata=kod)
            return hata(istek.cagri_id, kod, mesaj, http)

        if not istek.metin.strip():
            return reddet("bos_metin", "Metin boş", 400)
        if len(istek.metin) > EN_UZUN_METIN:
            return reddet("cok_uzun", f"Metin {EN_UZUN_METIN} karakterden uzun", 400)
        if not durum["hazir"]:
            mesaj = "Model yüklenemedi" if durum["sorun"] else "Model hâlâ yükleniyor, birkaç saniye sonra yeniden deneyin"
            return reddet("model_yok", mesaj, 503)
        try:
            with kilit:
                t1 = time.perf_counter()                          # t1 - t0: sıra bekleme (kilit)
                ham = parca["kodlayici"](istek.metin)             # 1024 ondalıklı sayı
            t2 = time.perf_counter()
            x8 = parca["donusturucu"].vektore_cevir(ham)           # 128 tam sayı (8-bit)
            t3 = time.perf_counter()
            sonuc, hesaplayan, cevrim = None, "python", None
            if parca["sim"] is not None and istek.mimari != "python":
                try:
                    sonuc = parca["sim"].siniflandir(x8, mimari=istek.mimari)   # assembly programı
                    hesaplayan, cevrim = "simulator", sonuc["cevrim"]
                except Exception as e:                            # sözleşme: Python hesabına geri düş
                    sonuc = None                                  # simülatör metni hiç görmez, mesajı güvenle yazılır
                    print(f"SİMÜLATÖR HATASI ({istek.mimari}) · {type(e).__name__}: {e} · Python hesabı kullanıldı",
                          flush=True)
            if sonuc is None:
                sonuc = siniflandir(parca["model"], x8)           # Python hesabı
            t4 = time.perf_counter()
            # Aşama süreleri standart Server-Timing başlığında (ms); JSON sözleşmesi değişmez.
            yanit.headers["Server-Timing"] = (f"bekleme;dur={1000 * (t1 - t0):.2f}, bge;dur={1000 * (t2 - t1):.2f}, "
                                              f"donusum;dur={1000 * (t3 - t2):.2f}, sim;dur={1000 * (t4 - t3):.2f}")
        except Exception as e:
            # Mesaj metin içerebilir: pencereye yalnızca hatanın türü yazılır, cevaba hiçbir ayrıntı konmaz.
            print(f"İÇ HATA · {type(e).__name__}", flush=True)
            return reddet("ic_hata", "Sınıflandırma sırasında hata", 500)
        defter.yaz(1000 * (t4 - t0), istek.mimari, hesaplayan, sonuc["olay_turu"])
        return {
            "cagri_id": istek.cagri_id,
            "durum": "tamam",
            "metin": istek.metin,
            "olay_turu": sonuc["olay_turu"],
            "anlam_puani": sonuc["anlam_puani"],
            "cevrim_sayisi": cevrim,
            "hesaplayan": hesaplayan,
        }

    return uygulama


# NE İŞE YARAR: Servisi 127.0.0.1:8100'de başlatır.
# KULLANAN: komut satırı (uv run python -m bom_calisma.servis)
def main() -> None:
    import uvicorn
    uvicorn.run(olustur(kayit=KAYIT_DOSYASI), host=ADRES, port=KAPI, access_log=False)   # erişim kaydı kapalı: metin hiçbir yere yazılmaz


if __name__ == "__main__":
    main()
