"""Sınıflandırmayı simülatörde çalıştırır (Adım 7).

Akıştaki yeri:
  servis ── x8 (128 int8) ──► [SimulatorSiniflandirici] ──► {olay_turu, anlam_puani, skorlar, çevrim…}
                                   │ belleğe yükle → program/siniflandir_risc.asm'yi çalıştır → bellekten oku

Sabit kısım (ağırlıklar, sapmalar, riskler) bir kez hazırlanır; her çağrıda yalnızca 128 baytlık
vektör yazılır ve program boru hattında çalıştırılır.
"""

from pathlib import Path

import numpy as np

from ..assembler import Program, cevir, komut_seti_yukle
from ..python_siniflandirici import Model
from .bellek import ayarlar_yukle
from .boru_hatti import BoruHatti
from .tek_cevrimli_islemci import Cekirdek

KOK = Path(__file__).resolve().parents[3]
PROGRAM_KLASORU = KOK / "program"
PROGRAMLAR = {"risc": "siniflandir_risc.asm",        # Adım 7: lb + mul, 128 tur
              "hibrit": "siniflandir_hibrit.asm",    # Adım 9: lw + dot4, 32 tur
              "cisc": "siniflandir_cisc.asm",        # Adım 9: vdotm, satır başına tek komut
              "hibrit_acik": "siniflandir_hibrit_acik.asm"}  # Adım 11: hibrit, döngü 4 kat açık (servis kullanmaz)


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
        self.program = self.programlar["risc"]
        self.tur_sayisi = len(model.turler)
        self.boyut = model.agirlik.shape[1]
        self.goruntu = self._sabit_goruntu()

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

    # NE İŞE YARAR: TEK ÇAĞRI: vektörü yazar, programı çalıştırır, sonucu okur.
    #   cekirdek="boru" (varsayılan, ölçüm) ya da "tek" (tek çevrimli, karşılaştırma için).
    #   tahmin: "yok" / "2bit" / "perceptron"; verilmezse simulator.json'daki.
    #   mimari: "risc" / "hibrit" / "cisc" / "hibrit_acik".  ayarlar: bu çağrı için farklı ayar (ör. vdotm yazmaç kipi).
    def siniflandir(self, x8: np.ndarray, cekirdek: str = "boru", tahmin: str = None,
                    mimari: str = "risc", ayarlar: dict = None) -> dict:
        if x8.shape != (self.boyut,):
            raise ValueError(f"vektör {self.boyut} boyutlu olmalı")
        y = self.yer
        veri = bytearray(self.goruntu)
        veri[y["cagri_vektoru"]:y["cagri_vektoru"] + self.boyut] = x8.astype(np.int8).tobytes()
        prog = self.programlar[mimari]
        ay = ayarlar or self.ayarlar
        p = Program(komutlar=prog.komutlar, veri=veri, kaynak=prog.kaynak)
        if cekirdek == "boru":
            cpu = BoruHatti(p, ay, self.ks, iz=False, tahmin=tahmin)   # tahmin None → simulator.json
        else:
            cpu = Cekirdek(p, ay, self.ks)
        s = cpu.calistir()
        if s.neden != "ecall":
            raise RuntimeError(f"simülatör durdu: {s.neden}")
        bellek = cpu.veri
        skorlar = [bellek.oku(y["skorlar"] + 4 * k, 4) for k in range(self.tur_sayisi)]
        kazanan = bellek.oku(y["sonuc"], 4)
        puan = bellek.oku(y["sonuc"] + 4, 4)
        return {"olay_turu": self.model.turler[kazanan], "anlam_puani": puan, "skorlar": skorlar,
                "cevrim": s.cevrim, "komut": s.komut_sayisi, "bekleme": s.bekleme, "bosaltma": s.bosaltma,
                "tahmin": s.tahmin, "ek_cevrim": s.ek_cevrim, "mimari": mimari}
