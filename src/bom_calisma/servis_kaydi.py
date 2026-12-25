"""Servis kaydı: her istek için bir satır (belge 5.1.1).

Yazılanlar: zaman, süre, program, hesabın yeri, olay türü, hata kodu.
ASLA yazılmayanlar: çağrı metni, vektörü, çağrı numarası. Bu fonksiyon metni hiç almaz.

Dosya: kayit/servis_kaydi.jsonl  (depoya girmez; her satır ayrı bir JSON)
"""

import json
import threading
from datetime import datetime
from pathlib import Path
from typing import Optional


# NE İŞE YARAR: Satırları dosyanın sonuna ekler. Yazamazsa çağrıyı durdurmaz, bir kez uyarır.
# KULLANAN: servis.py.  dosya None ise hiçbir şey yazmaz (testler).
class ServisKaydi:
    def __init__(self, dosya: Optional[Path]):
        self.dosya = dosya
        self.kilit = threading.Lock()          # aynı anda gelen iki istek satırları karıştırmasın
        self.uyarildi = False

    def yaz(self, sure_ms: float, program: Optional[str], hesaplayan: Optional[str] = None,
            olay_turu: Optional[str] = None, hata: Optional[str] = None) -> None:
        if self.dosya is None:
            return
        satir = json.dumps({"zaman": datetime.now().astimezone().isoformat(timespec="seconds"),
                            "sure_ms": round(sure_ms, 1), "program": program, "hesaplayan": hesaplayan,
                            "olay_turu": olay_turu, "hata": hata}, ensure_ascii=False)
        with self.kilit:
            try:
                self.dosya.parent.mkdir(parents=True, exist_ok=True)
                with self.dosya.open("a", encoding="utf-8") as f:
                    f.write(satir + "\n")
            except OSError as e:
                if not self.uyarildi:
                    print(f"KAYIT YAZILAMADI · {type(e).__name__} · servis çalışmaya devam ediyor", flush=True)
                self.uyarildi = True
