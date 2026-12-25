"""Sınıflandırmayı simülatörde çalıştırır.

Akıştaki yeri:
  servis ── x8 (128 int8) ──► [SimulatorSiniflandirici] ──► {olay_turu, anlam_puani, skorlar, çevrim…}
                                   │ belleğe yükle → program/siniflandir_<mimari>.asm'yi çalıştır → bellekten oku

Sabit kısım (ağırlıklar, sapmalar, riskler) bir kez hazırlanır; her çağrıda yalnızca 128 baytlık
vektör yazılır ve program boru hattında çalıştırılır.

Satır nöronunun ağırlık belleği açılışta bir kez program/agirlik_kopyala.asm ile doldurulur ve bilinen
bir vektörle sınanır; çağrılar arasında silinmez.
"""

from pathlib import Path

import numpy as np

from ..assembler import Program, cevir, komut_seti_yukle
from ..python_siniflandirici import Model, siniflandir
from .bellek import ayarlar_yukle
from .boru_hatti import BoruHatti
from .satir_noronu import AgirlikBellegi
from .tek_cevrimli_islemci import Cekirdek

KOK = Path(__file__).resolve().parents[3]
PROGRAM_KLASORU = KOK / "program"
PROGRAMLAR = {"risc": "siniflandir_risc.asm",        # standart: lb + mul, 128 tur
              "hibrit": "siniflandir_hibrit.asm",    # dört çarpımlı: lw + dot4, 32 tur
              "noron": "siniflandir_noron.asm"}      # satır nöronlu: noron, döngü yok (servisin varsayılanı)
KOPYALA = "agirlik_kopyala.asm"
SINAMA_VEKTORU = np.array([(37 * i) % 255 - 127 for i in range(128)], dtype=np.int8)   # -127..127, sabit


# NE İŞE YARAR: Belleği hazırlar, programı simülatörde çalıştırır, skorları ve puanı bellekten okur.
# KULLANAN: servis.py, testler. Üç program da bir kez çevrilir; her çağrıda mimari seçilir.
class SimulatorSiniflandirici:
    def __init__(self, model: Model, ayarlar: dict = None, ks: dict = None):
        self.model = model
        self.ayarlar = ayarlar or ayarlar_yukle()
        self.ks = ks or komut_seti_yukle()
        self.yer = {ad: v["adres"] for ad, v in self.ayarlar["bellek"]["veri_yerlesimi"].items()}
        self.programlar = {m: cevir((PROGRAM_KLASORU / dosya).read_text(encoding="utf-8"), self.ks)
                           for m, dosya in PROGRAMLAR.items()}
        self.tur_sayisi = len(model.turler)
        self.boyut = model.agirlik.shape[1]
        self.goruntu = self._sabit_goruntu()
        self.agirlik = AgirlikBellegi(self.ayarlar["noron"]["agirlik_bellegi_bayt"])
        self.kopyalama_cevrimi = self._agirliklari_kopyala()
        self._kopyayi_sina()

    # NE İŞE YARAR: Çağrıdan bağımsız veriyi bellek görüntüsüne yazar (bir kez).
    def _sabit_goruntu(self) -> bytearray:
        y, n = self.yer, self.tur_sayisi
        g = bytearray(y["sonuc"] + 8)
        w = self.model.agirlik.astype(np.int8).tobytes()                  # 18 × 128, satır satır
        g[y["agirliklar"]:y["agirliklar"] + len(w)] = w
        b = self.model.sapma.astype("<i4").tobytes()                       # little-endian int32
        g[y["sapmalar"]:y["sapmalar"] + len(b)] = b
        g[y["riskler"]:y["riskler"] + n] = bytes(int(r) for r in self.model.riskler)
        return g

    # NE İŞE YARAR: Kopyalama programını bir kez çalıştırır; nöronun belleği dolar. Çevrim sayısını döndürür.
    def _agirliklari_kopyala(self) -> int:
        prog = cevir((PROGRAM_KLASORU / KOPYALA).read_text(encoding="utf-8"), self.ks)
        s = BoruHatti(Program(komutlar=prog.komutlar, veri=self.goruntu, kaynak=prog.kaynak), self.ayarlar, self.ks,
                      iz=False, agirlik=self.agirlik).calistir()
        if s.neden != "ecall":
            raise RuntimeError(f"ağırlık kopyalama programı durdu: {s.neden}")
        return s.cevrim

    # NE İŞE YARAR: Kopya eksik ya da eskiyse hemen anlaşılsın: bilinen bir vektörün 18 skoru Python ile aynı olmalı.
    # KULLANAN: açılış. Hata verirse servis hazır olmaz.
    def _kopyayi_sina(self) -> None:
        if self.siniflandir(SINAMA_VEKTORU, mimari="noron")["skorlar"] != siniflandir(self.model, SINAMA_VEKTORU)["skorlar"]:
            raise RuntimeError("satır nöronunun ağırlık kopyası yanlış")

    # NE İŞE YARAR: TEK ÇAĞRI: vektörü yazar, programı çalıştırır, sonucu okur.
    #   cekirdek="boru" (varsayılan, ölçüm) ya da "tek" (tek çevrimli, karşılaştırma için).
    #   tahmin: "yok" / "2bit"; verilmezse simulator.json'daki.
    #   mimari: "noron" / "hibrit" / "risc".
    def siniflandir(self, x8: np.ndarray, cekirdek: str = "boru", tahmin: str = None, mimari: str = "noron") -> dict:
        if x8.shape != (self.boyut,):
            raise ValueError(f"vektör {self.boyut} boyutlu olmalı")
        y = self.yer
        veri = bytearray(self.goruntu)
        veri[y["cagri_vektoru"]:y["cagri_vektoru"] + self.boyut] = x8.astype(np.int8).tobytes()
        prog = self.programlar[mimari]
        p = Program(komutlar=prog.komutlar, veri=veri, kaynak=prog.kaynak)
        if cekirdek == "boru":
            cpu = BoruHatti(p, self.ayarlar, self.ks, iz=False, tahmin=tahmin, agirlik=self.agirlik)
        else:
            cpu = Cekirdek(p, self.ayarlar, self.ks, agirlik=self.agirlik)
        s = cpu.calistir()
        if s.neden != "ecall":
            raise RuntimeError(f"simülatör durdu: {s.neden}")
        bellek = cpu.veri
        skorlar = [bellek.oku(y["skorlar"] + 4 * k, 4) for k in range(self.tur_sayisi)]
        kazanan = bellek.oku(y["sonuc"], 4)
        puan = bellek.oku(y["sonuc"] + 4, 4)
        return {"olay_turu": self.model.turler[kazanan], "anlam_puani": puan, "skorlar": skorlar,
                "cevrim": s.cevrim, "komut": s.komut_sayisi, "bekleme": s.bekleme, "bosaltma": s.bosaltma,
                "tahmin": s.tahmin, "ek_cevrim": s.ek_cevrim, "mimari": mimari,
                "bellek_okuma": s.bellek_okuma, "bellek_yazma": s.bellek_yazma, "agirlik_okuma": s.agirlik_okuma}
