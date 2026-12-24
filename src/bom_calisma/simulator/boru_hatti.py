"""5 aşamalı boru hattı (Adım 6).

Tek çevrimli çekirdekte bir komut beş işin hepsini bir çevrimde yapıyordu. Burada her iş ayrı bir
çevrimdir ve her çevrimde beş komut aynı anda farklı aşamalardadır (çamaşır makinesi + kurutma
makinesi + ütü aynı anda çalışır):

    çevrim:   1    2    3    4    5    6    7
    komut 1:  IF   ID   EX   MEM  WB
    komut 2:       IF   ID   EX   MEM  WB
    komut 3:            IF   ID   EX   MEM  WB

İdealde her çevrimde bir komut biter (CPI → 1) ama saat çok daha hızlıdır (en yavaş İŞ kadar,
en yavaş KOMUT kadar değil). Üç şey bu ideali bozar; simülatörün ölçtüğü tam olarak bunlar:

  1. Veri çakışması: komut, önceki komutun henüz yazılmamış sonucunu ister.
     Çözüm A, yönlendirme (forwarding): sonuç EX/MEM ya da MEM/WB kaydından doğrudan EX'e verilir.
     Çözüm B, bekleme (stall): yönlendirme yoksa ya da yetmiyorsa komut ID'de bekletilir.
     lw'nin değeri ancak MEM sonunda belli olur → lw'den hemen sonra kullanılırsa 1 çevrim bekleme
     yönlendirmeyle bile kaçınılmazdır (load-use).
  2. Kontrol çakışması: dallanma EX'te çözülür. O ana kadar arkasından 2 komut getirilmiştir
     IF'te tahmin edilen adresten. Tahmin yanlış çıkarsa bu 2 komut çöpe atılır → 2 çevrim ceza.
     Tahmin: yok (hep "alınmayacak") / 2-bit sayaç / perceptron (Adım 8, dallanma_tahmini.py).
  3. Yapısal çakışma: Harvard bellek sayesinde yok (komut ve veri aynı çevrimde okunabilir).
  4. Çok çevrimli komut (vdotm, CISC, Adım 9): EX aşaması 3 + 3n çevrim meşgul kalır; arkadaki
     komutlar bekler, öndekiler (MEM, WB) bitmeye devam eder. Ölçü: ek_cevrim.

Yazmaç dosyası çevrimin ilk yarısında yazılır, ikinci yarısında okunur: WB ile ID aynı çevrimde
aynı yazmaca dokunursa ID yeni değeri görür.

Doğruluk ölçütü: her program tek çevrimli çekirdekle AYNI sonucu vermeli; yalnızca çevrim sayısı farklı.
"""

from collections import Counter

from ..assembler import Program, komut_seti_yukle
from ..tam_sayi_islemleri import isaretsiz32, sar32
from .bellek import Istisna, KomutBellegi, VeriBellegi, ayarlar_yukle
from .tek_cevrimli_islemci import BOY, Sonuc, cozme_tablosu, cozumle, vdotm_ayar, vdotm_hesapla, vdotm_maliyet, yurut
from .dallanma_tahmini import HedefTamponu, tahminci_olustur

# Hangi komut grubu hangi kaynak yazmaçları okur (çakışma denetimi için)
OKUNAN = {"R": (1, 1), "I-alu": (1, 0), "yükle": (1, 0), "sakla": (1, 1), "dallan": (1, 1),
          "jalr": (1, 0), "jal": (0, 0), "lui": (0, 0), "auipc": (0, 0), "ecall": (0, 0), "ozel": (1, 1)}


# NE İŞE YARAR: Boru hattında ilerleyen bir komutun kaydı (aşamalar arası kayıtların içeriği).
class Kayit:
    __slots__ = ("no", "pc", "kod", "ad", "a", "s", "r1", "r2", "sonuc", "okunan", "istisna", "tahmin")

    def __init__(self, no, pc, kod=None, istisna=None):
        self.no = no                                           # kaçıncı getirme (şemada satır no)
        self.pc, self.kod, self.istisna = pc, kod, istisna     # kod: 32-bit ham komut (IF'te gelir)
        self.ad = self.a = self.s = None                       # ID'de doldurulur
        self.r1 = self.r2 = self.sonuc = self.okunan = None
        self.tahmin = pc + 4                                   # IF'in tahmin ettiği sonraki adres

    # rd'ye yazılacak değer (WB'de ya da yönlendirmede kullanılır)
    def deger(self):
        return {"alu": self.sonuc, "bellek": self.okunan, "pc+4": sar32(self.pc + 4)}[self.s["kaynak"]]

    def yazar(self, r):        # bu komut r yazmacına yazacak mı?
        return self.s is not None and self.s["yaz"] and r != 0 and self.a["rd"] == r


# NE İŞE YARAR: 5 aşamalı boru hattı: yönlendirme, load-use beklemesi, 2 çevrimlik dallanma cezası, iz.
# KULLANAN: testler, komut satırı.  İLERİDE: Adım 8'de tahminci IF'e eklenir; Adım 7–9'da servis ve ölçümler.
class BoruHatti:
    def __init__(self, program: Program, ayarlar: dict = None, ks: dict = None,
                 yonlendirme: bool = None, iz: bool = None, tahmin: str = None):
        ay = ayarlar or ayarlar_yukle()
        bh = ay["boru_hatti"]
        self.yonlendirme = bh["yonlendirme"] if yonlendirme is None else yonlendirme
        dt = ay["dallanma_tahmini"]
        self.tahminci = tahminci_olustur(tahmin or dt["yontem"], dt)
        # "yok" kipinde hedef tamponu da yok: Adım 6'daki davranışın birebir aynısı
        self.btb = None if self.tahminci.ad == "yok" else HedefTamponu(dt["hedef_tamponu"]["boyut"])
        self.kosullu = self.yanlis = 0          # çözülen koşullu dallanma / yanlış tahmin edilen
        self.vdotm_kip, self.vdotm_sabit = vdotm_ayar(ay)
        self.cok_kalan = None                    # çok çevrimli komutun (vdotm) EX'te kalan çevrimi
        self.ek_cevrim = 0
        self.iz_tut = bh["iz"] if iz is None else iz
        self.en_fazla_cevrim = ay["en_fazla_cevrim"]
        self.komut = KomutBellegi(program.komutlar, ay["bellek"]["komut_bellegi_bayt"])
        self.veri = VeriBellegi(ay["bellek"]["veri_bellegi_bayt"], bytes(program.veri))
        self.tablo = cozme_tablosu(ks or komut_seti_yukle())
        self.x = [0] * 32
        self.pc = 0
        # aşamalar arası kayıtlar (None = boş / kabarcık)
        self.if_id = self.id_ex = self.ex_mem = self.mem_wb = None
        self.getirme_durdu = False          # ecall görüldü: yeni komut getirme
        self.tutulan = None                 # beklemede IF'te tutulan komut (yeniden getirilmez)
        self.getirme_sayisi = 0
        self.cevrim = self.tamamlanan = self.bekleme = self.bosaltma = 0
        self.dagilim = Counter()
        self.iz = [] if self.iz_tut else None
        self.bitti = False

    # NE İŞE YARAR: IF: pc'deki komutu getirir. Program dışıysa hata hemen verilmez: belki yanlış
    #   yoldadır ve çöpe atılacaktır. Kayıt EX'e ulaşırsa (yani gerçekten çalışacaksa) hata verilir.
    def _getir(self):
        self.getirme_sayisi += 1
        try:
            k = Kayit(self.getirme_sayisi, self.pc, kod=self.komut.getir(self.pc))
        except Istisna as e:
            return Kayit(self.getirme_sayisi, self.pc, istisna=e.neden)
        # Tahmin: hedef tamponunda bu adres var mı? Varsa atlama hep, dallanma tahminciye göre alınır.
        if self.btb is not None:
            e = self.btb.bul(self.pc)
            if e is not None and (e[2] == "atla" or self.tahminci.tahmin(self.pc)):
                k.tahmin = e[1]
        return k

    # NE İŞE YARAR: EX için işlenen değeri: önce yönlendirme (en yeni sonuç), yoksa ID'de okunan.
    def _islenen(self, r, okunan, mem, wb):
        if self.yonlendirme and r != 0:
            if mem is not None and mem.yazar(r):         # bir önceki komut (şimdi MEM'de)
                return mem.deger()
            if wb is not None and wb.yazar(r):           # iki önceki komut (şimdi WB'de)
                return wb.deger()
        return okunan

    # NE İŞE YARAR: BİR ÇEVRİM. Aşamalar sondan başa işlenir (WB önce), sonra kayıtlar bir ileri kayar.
    def adim(self) -> bool:
        self.cevrim += 1
        wb, mem, ex, idk = self.mem_wb, self.ex_mem, self.id_ex, self.if_id

        # ---- WB: sonucu yazmaca yaz (çevrimin ilk yarısı)
        if wb is not None:
            if wb.s["yaz"] and wb.a["rd"] != 0:
                self.x[wb.a["rd"]] = wb.deger()
            self.tamamlanan += 1
            self.dagilim[wb.ad] += 1
            if wb.ad == "ecall":
                self.bitti = True

        # ---- MEM: bellek okuma / yazma
        if mem is not None:
            if mem.s["oku"]:
                boy, isaretli = BOY[mem.ad]
                mem.okunan = self.veri.oku(mem.sonuc, boy, isaretli, mem.pc)
            elif mem.s["yazb"]:
                self.veri.yaz(mem.sonuc, BOY[mem.ad][0], mem.r2, mem.pc)

        # ---- EX: hesapla; dallanma/atlama burada çözülür, tahmin burada denetlenir
        hedef = None                             # yanlış tahminde gidilecek doğru adres
        if ex is not None:
            if ex.istisna:                       # buraya geldiyse doğru yoldadır → gerçek hata
                raise Istisna(ex.istisna, ex.pc)
            if ex.ad == "vdotm":                 # CISC: EX aşaması n eleman boyunca meşgul
                if self.cok_kalan is None:       # ilk çevrim: işlenenleri al, işi yap, süreyi hesapla
                    ex.r1 = self._islenen(ex.a["rs1"], ex.r1, mem, wb)
                    ex.r2 = self._islenen(ex.a["rs2"], ex.r2, mem, wb)
                    n = self.vdotm_sabit if self.vdotm_kip == "sabit" else \
                        self._islenen(ex.a["rd"], self.x[ex.a["rd"]], mem, wb)   # 2. çevrimde aynı kapıdan
                    ex.sonuc = vdotm_hesapla(self.veri, ex.r1, ex.r2, n, ex.pc)
                    self.cok_kalan = vdotm_maliyet(n, self.vdotm_kip) - 1
                if self.cok_kalan > 0:           # hâlâ meşgul: arkadakiler bekler, MEM'e kabarcık
                    self.cok_kalan -= 1
                    self.ek_cevrim += 1
                    if self.iz_tut:
                        self.iz.append({"cevrim": self.cevrim, "olay": "çok çevrim", "cope": [],
                                        "IF": None, "ID": idk.pc if idk else None, "EX": ex.pc,
                                        "MEM": mem.pc if mem else None, "WB": wb.pc if wb else None,
                                        "no": {a: k.no for a, k in (("ID", idk), ("EX", ex), ("MEM", mem), ("WB", wb))
                                               if k is not None}})
                    self.mem_wb, self.ex_mem = mem, None
                    return not self.bitti
                self.cok_kalan = None            # son çevrim: normal akışla MEM'e geçer
            elif ex.ad != "ecall":
                ex.r1 = self._islenen(ex.a["rs1"], ex.r1, mem, wb)
                ex.r2 = self._islenen(ex.a["rs2"], ex.r2, mem, wb)
                ex.sonuc, gidilen = yurut(ex.ad, ex.a, ex.s, ex.pc, ex.r1, ex.r2)
                gercek = isaretsiz32(ex.pc + 4 if gidilen is None else gidilen)
                if ex.s["dal"]:                  # koşullu dallanma: tahminciyi eğit
                    self.kosullu += 1
                    self.tahminci.guncelle(ex.pc, gidilen is not None)
                if self.btb is not None and gidilen is not None:
                    self.btb.yaz(ex.pc, gercek, "dal" if ex.s["dal"] else "atla")
                if gercek != ex.tahmin:          # yanlış yoldan getirdik
                    hedef = gercek
                    self.yanlis += ex.s["dal"]

        # ---- ID: çöz, çakışma denetle, yazmaçları oku (çevrimin ikinci yarısı: WB'nin yazdığını görür)
        bekle = False
        if idk is not None and idk.istisna is None and idk.s is None:     # beklerken tekrar çözme
            try:
                idk.ad, idk.a, idk.s = cozumle(self.tablo, idk.kod, idk.pc)
            except Istisna as e:
                idk.istisna = e.neden
        if idk is not None and idk.istisna is None:
            o1, o2 = OKUNAN[idk.s["ad"]]
            kullanilan = [r for r, o in ((idk.a["rs1"], o1), (idk.a["rs2"], o2)) if o and r]
            if idk.ad == "vdotm" and self.vdotm_kip == "yazmac" and idk.a["rd"]:
                kullanilan.append(idk.a["rd"])      # uzunluk rd'den okunur
            if self.yonlendirme:
                # load-use: EX'teki komut yükleme ve sonucunu bu komut istiyor → 1 çevrim bekle
                bekle = ex is not None and ex.s["oku"] and any(ex.yazar(r) for r in kullanilan)
            else:
                # yönlendirme yok: sonuç yazmaca yazılana (WB) kadar bekle
                bekle = any((ex is not None and ex.yazar(r)) or (mem is not None and mem.yazar(r))
                            for r in kullanilan)
            if not bekle:
                idk.r1, idk.r2 = self.x[idk.a["rs1"]], self.x[idk.a["rs2"]]

        # ---- IF: sıradaki komutu getir ("alınmayacak" varsayımı: pc+4)
        getirilen = None
        if self.tutulan is not None:             # beklemeden kalan komut: aynı komut IF'te durur
            getirilen, self.tutulan = self.tutulan, None
        elif not self.getirme_durdu:
            getirilen = self._getir()

        # ---- iz (kayıtlar kaymadan önce: bu çevrimde hangi aşamada kim vardı)
        olay = "boşaltma" if hedef is not None else "bekleme" if bekle else ""
        cope = []                                # bu çevrimde çöpe atılan komutların getirme no'ları
        if hedef is not None:
            cope = [k.no for k in (idk, getirilen) if k is not None]
        elif not bekle and idk is not None and idk.istisna is None and idk.ad == "ecall" and getirilen:
            cope = [getirilen.no]
        if self.iz_tut:
            asamalar = {"IF": getirilen, "ID": idk, "EX": ex, "MEM": mem, "WB": wb}
            self.iz.append({"cevrim": self.cevrim, "olay": olay, "cope": cope,
                            **{a: (k.pc if k else None) for a, k in asamalar.items()},
                            "no": {a: k.no for a, k in asamalar.items() if k is not None}})

        # ---- kayıtları kaydır
        self.mem_wb, self.ex_mem = mem, ex
        if hedef is not None:                    # yanlış yol: ID ve IF'teki 2 komut çöpe
            self.id_ex = self.if_id = None
            self.pc = isaretsiz32(hedef)
            self.bosaltma += 2
            self.tutulan = None
            self.getirme_durdu = False           # çöpe giden bir ecall getirmeyi durdurmuş olabilir
        elif bekle:                              # ID ve IF yerinde kalır, EX'e kabarcık girer
            self.id_ex = None
            self.tutulan = getirilen
            self.bekleme += 1
        else:
            self.id_ex = idk
            if idk is not None and idk.istisna is None and idk.ad == "ecall":
                self.getirme_durdu = True        # ecall'dan sonrası çalışmayacak
                self.if_id = None
            else:
                self.if_id = getirilen
                if getirilen is not None:
                    self.pc = isaretsiz32(getirilen.tahmin)      # tahmin edilen sonraki adres
        return not self.bitti

    # NE İŞE YARAR: ecall WB'ye ulaşana ya da bir istisnaya kadar çalıştırır.
    def calistir(self) -> Sonuc:
        neden = "ecall"
        try:
            while self.adim():
                if self.cevrim >= self.en_fazla_cevrim:
                    raise Istisna(f"çevrim sınırı aşıldı ({self.en_fazla_cevrim}); sonsuz döngü?", self.pc)
        except Istisna as e:
            neden = str(e)
        return Sonuc(list(self.x), self.pc, self.cevrim, self.tamamlanan, neden, self.dagilim,
                     self.bekleme, self.bosaltma, self.iz,
                     {"yontem": self.tahminci.ad, "kosullu": self.kosullu, "yanlis": self.yanlis,
                      "isabet": 1 - self.yanlis / self.kosullu if self.kosullu else 1.0},
                     self.ek_cevrim)


# NE İŞE YARAR: İzi ders kitabındaki boru hattı şeması olarak yazar: her GETİRME bir satır
#   (döngüde aynı komut her turda yeni satır), sütunlar çevrim. Çöpe atılan komutlar "✗" ile biter.
# KULLANAN: komut satırı, rapor.  İLERİDE: web görüntüleyici aynı izi okur (Adım 11).
def sema(iz: list, kaynak: list = None, en_fazla_cevrim: int = 24) -> str:
    iz = iz[:en_fazla_cevrim]
    satirlar, pcler, cope = {}, {}, {}
    for c in iz:
        for asama, no in c["no"].items():
            satirlar.setdefault(no, {})[c["cevrim"]] = asama
            pcler[no] = c[asama]
        for no in c["cope"]:
            cope[no] = c["cevrim"] + 1               # bir sonraki çevrimde yok
    G = 4
    ust = f"{'':<8}" + "".join(f"{c['cevrim']:<{G}}" for c in iz)
    govde = []
    for no in sorted(satirlar):
        hucre = []
        for c in iz:
            n = c["cevrim"]
            if n in satirlar[no]:
                hucre.append(f"{satirlar[no][n]:<{G}}")
            elif cope.get(no) == n:
                hucre.append(f"{'✗':<{G}}")
            else:
                hucre.append(" " * G)
        pc = pcler[no]
        metin = kaynak[pc // 4][1].split("#")[0].strip() if kaynak and pc // 4 < len(kaynak) else "(program dışı)"
        not_ = "   ← çöpe atıldı" if no in cope else ""
        govde.append(f"{pc:#06x}".ljust(8) + "".join(hucre) + f"  {metin}{not_}")
    olaylar = f"{'olay':<8}" + "".join(f"{('bekle' if c['olay'] == 'bekleme' else 'boşalt' if c['olay'] else '')[:G - 1]:<{G}}" for c in iz)
    return "\n".join([ust] + govde + [olaylar])
