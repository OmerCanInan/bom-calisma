"""Tek çevrimli işlemci çekirdeği (Adım 5).

Her komut tek çevrimde baştan sona çalışır (CPI = 1):

    IF  komutu getir        komut = komut_bellegi[pc]
    ID  çöz                 alanlar (rd, rs1, rs2, imm) + kontrol sinyalleri + yazmaçları oku
    EX  hesapla             ALU: a (rs1 ya da pc)  işlem  b (rs2 ya da imm)
    MEM bellek              lw/lb… okur, sw/sb… yazar
    WB  geri yaz            rd ← ALU sonucu | bellekten okunan | pc+4
        sonraki pc          pc+4 | dallanma hedefi | atlama hedefi

Bu beş iş Adım 6'da ayrı çevrimlere bölünecek (boru hattı). Tek çevrimde saat periyodu en yavaş
komuta (lw: beş işin hepsi) göre ayarlanmak zorundadır; boru hattının çözdüğü sorun budur.

Kodlamalar ayarlar/komut_seti.json'dan okunur (assembler ile aynı kaynak).
"""

from collections import Counter
from dataclasses import dataclass, field

from ..assembler import Program, komut_seti_yukle
from ..tam_sayi_islemleri import isaretsiz32, sar32
from .bellek import Istisna, KomutBellegi, VeriBellegi, ayarlar_yukle
from .satir_noronu import AgirlikBellegi, SatirNoronu, dot4


# ------------------------------------------------------------------ kontrol birimi
# NE İŞE YARAR: Ders kitabındaki ana kontrol birimi: opcode → veri yolundaki seçiciler ve izinler.
#   yaz      RegWrite  rd'ye yazılacak mı
#   b_imm    ALUSrc    ALU'nun ikinci girişi imm mi (1) rs2 mi (0)
#   a_pc     -         ALU'nun ilk girişi pc mi (auipc, jal) rs1 mi
#   oku      MemRead   bellekten okunacak mı
#   yazb     MemWrite  belleğe yazılacak mı
#   kaynak   MemtoReg  rd'ye ne yazılır: "alu" | "bellek" | "pc+4" (jal/jalr)
#   dal      Branch    koşullu dallanma
#   atla     Jump      koşulsuz atlama: "jal" (pc+imm) | "jalr" (rs1+imm)
# KULLANAN: calistir_komut.  İLERİDE: boru hattında bu sinyaller aşamadan aşamaya taşınır (Adım 6).
KONTROL = {
    0b0110011: dict(ad="R",      yaz=1, b_imm=0, a_pc=0, oku=0, yazb=0, kaynak="alu",    dal=0, atla=None),
    0b0010011: dict(ad="I-alu",  yaz=1, b_imm=1, a_pc=0, oku=0, yazb=0, kaynak="alu",    dal=0, atla=None),
    0b0000011: dict(ad="yükle",  yaz=1, b_imm=1, a_pc=0, oku=1, yazb=0, kaynak="bellek", dal=0, atla=None),
    0b0100011: dict(ad="sakla",  yaz=0, b_imm=1, a_pc=0, oku=0, yazb=1, kaynak=None,     dal=0, atla=None),
    0b1100011: dict(ad="dallan", yaz=0, b_imm=0, a_pc=0, oku=0, yazb=0, kaynak=None,     dal=1, atla=None),
    0b1101111: dict(ad="jal",    yaz=1, b_imm=1, a_pc=1, oku=0, yazb=0, kaynak="pc+4",   dal=0, atla="jal"),
    0b1100111: dict(ad="jalr",   yaz=1, b_imm=1, a_pc=0, oku=0, yazb=0, kaynak="pc+4",   dal=0, atla="jalr"),
    0b0110111: dict(ad="lui",    yaz=1, b_imm=1, a_pc=0, oku=0, yazb=0, kaynak="alu",    dal=0, atla=None),
    0b0010111: dict(ad="auipc",  yaz=1, b_imm=1, a_pc=1, oku=0, yazb=0, kaynak="alu",    dal=0, atla=None),
    0b1110011: dict(ad="ecall",  yaz=0, b_imm=0, a_pc=0, oku=0, yazb=0, kaynak=None,     dal=0, atla=None),
    # custom-0 alanı, bizim komutlarımız: dot4 ve noron. R biçimi, 2 yazmaç okunur.
    0b0001011: dict(ad="ozel",   yaz=1, b_imm=0, a_pc=0, oku=0, yazb=0, kaynak="alu",    dal=0, atla=None),
}

# NE İŞE YARAR: ALU'nun yapabildiği işlemler. a ve b 32-bit işaretli; sonuç 32 bite sarılır.
# KULLANAN: calistir_komut.
ALU = {
    "add":  lambda a, b: sar32(a + b),
    "sub":  lambda a, b: sar32(a - b),
    "and":  lambda a, b: a & b,
    "or":   lambda a, b: a | b,
    "xor":  lambda a, b: a ^ b,
    "sll":  lambda a, b: sar32(a << (b & 31)),
    "srl":  lambda a, b: sar32(isaretsiz32(a) >> (b & 31)),     # soldan 0 gelir
    "sra":  lambda a, b: a >> (b & 31),                        # soldan işaret biti gelir
    "slt":  lambda a, b: int(a < b),
    "sltu": lambda a, b: int(isaretsiz32(a) < isaretsiz32(b)),
    "mul":  lambda a, b: sar32(a * b),                         # alt 32 bit
    "dot4": lambda a, b: dot4(a, b),                           # 4 çarpım aynı çevrimde
    "b":    lambda a, b: b,                                    # lui: imm'i olduğu gibi geçir
}
# Komut adı → ALU işlemi (aynı ada sahip olanlar kendileri)
ALU_ISLEMI = {"addi": "add", "andi": "and", "ori": "or", "xori": "xor", "slti": "slt", "sltiu": "sltu",
              "slli": "sll", "srli": "srl", "srai": "sra", "lui": "b"}
# Dallanma koşulları
KOSUL = {
    "beq":  lambda a, b: a == b,
    "bne":  lambda a, b: a != b,
    "blt":  lambda a, b: a < b,
    "bge":  lambda a, b: a >= b,
    "bltu": lambda a, b: isaretsiz32(a) < isaretsiz32(b),
    "bgeu": lambda a, b: isaretsiz32(a) >= isaretsiz32(b),
}
# Yükleme/saklama boyu ve işareti
BOY = {"lb": (1, True), "lh": (2, True), "lw": (4, True), "lbu": (1, False), "lhu": (2, False),
       "sb": (1, None), "sh": (2, None), "sw": (4, None)}


# ------------------------------------------------------------------ çözücü (ID)
# NE İŞE YARAR: n bitlik alanı işaretli sayıya çevirir (en soldaki bit 1 ise eksi).
def isaret_uzat(deger: int, bit: int) -> int:
    return deger - (1 << bit) if deger >> (bit - 1) & 1 else deger


# NE İŞE YARAR: 32-bit komuttan alanları çıkarır. Assembler'daki kodla()'nın tersi.
# KULLANAN: Cekirdek.cozumle.
def alanlari_ayir(k: int) -> dict:
    a = dict(opcode=k & 0x7F, rd=(k >> 7) & 0x1F, funct3=(k >> 12) & 0x7,
             rs1=(k >> 15) & 0x1F, rs2=(k >> 20) & 0x1F, funct7=k >> 25)
    a["imm_I"] = isaret_uzat(k >> 20, 12)
    a["imm_S"] = isaret_uzat(((k >> 25) << 5) | ((k >> 7) & 0x1F), 12)
    a["imm_B"] = isaret_uzat((((k >> 31) & 1) << 12) | (((k >> 7) & 1) << 11)
                             | (((k >> 25) & 0x3F) << 5) | (((k >> 8) & 0xF) << 1), 13)
    a["imm_U"] = sar32(k & 0xFFFFF000)
    a["imm_J"] = isaret_uzat((((k >> 31) & 1) << 20) | (((k >> 12) & 0xFF) << 12)
                             | (((k >> 20) & 1) << 11) | (((k >> 21) & 0x3FF) << 1), 21)
    return a


# NE İŞE YARAR: komut_seti.json'dan "(opcode, funct3, funct7) → komut adı" tablosunu kurar.
# KULLANAN: Cekirdek.  dot4 ve noron da buradan bulunur.
def cozme_tablosu(ks: dict) -> dict:
    tablo = {}
    for ad, t in ks.items():
        op = int(t["opcode"], 2)
        f3 = int(t["funct3"], 2) if "funct3" in t else None
        f7 = int(t["funct7"], 2) if "funct7" in t else None
        if t["bicim"] in ("U", "J"):
            tablo[(op, None, None)] = ad
        elif t["bicim"] == "R" or ad in ("slli", "srli", "srai"):
            tablo[(op, f3, f7)] = ad                      # funct7 de ayırt eder (add/sub, srli/srai)
        else:
            tablo[(op, f3, None)] = ad
    return tablo


# NE İŞE YARAR: ID aşaması: komutun adını, alanlarını ve kontrol sinyallerini bulur.
# KULLANAN: Cekirdek (tek çevrim), BoruHatti (Adım 6).
def cozumle(tablo: dict, k: int, pc: int) -> tuple:
    a = alanlari_ayir(k)
    op = a["opcode"]
    if op not in KONTROL:
        raise Istisna(f"geçersiz komut {k:08x} (bilinmeyen opcode)", pc)
    ad = (tablo.get((op, a["funct3"], a["funct7"]))
          or tablo.get((op, a["funct3"], None))
          or tablo.get((op, None, None)))
    if ad is None or (ad == "ecall" and k != 0x73):
        raise Istisna(f"geçersiz komut {k:08x}", pc)
    imm = {"I-alu": a["imm_I"], "yükle": a["imm_I"], "jalr": a["imm_I"], "sakla": a["imm_S"],
           "dallan": a["imm_B"], "jal": a["imm_J"], "lui": a["imm_U"], "auipc": a["imm_U"]}
    a["imm"] = imm.get(KONTROL[op]["ad"], 0)
    if ad in ("slli", "srli", "srai"):
        a["imm"] = a["rs2"]                            # kaydırma miktarı = imm'in alt 5 biti
    return ad, a, KONTROL[op]


# NE İŞE YARAR: EX aşaması: ALU sonucu ve (varsa) gidilecek adres. hedef None ise sıradaki komut (pc+4).
#   Yükleme/saklamada sonuc = bellek adresi; jal/jalr'de sonuc = hedef adres.
# KULLANAN: Cekirdek, BoruHatti.
def yurut(ad: str, a: dict, s: dict, pc: int, r1: int, r2: int) -> tuple:
    alu_a = pc if s["a_pc"] else r1
    alu_b = a["imm"] if s["b_imm"] else r2
    sonuc = ALU[ALU_ISLEMI.get(ad, ad if ad in ALU else "add")](alu_a, alu_b)
    hedef = None
    if s["dal"] and KOSUL[ad](r1, r2):
        hedef = pc + a["imm"]
    elif s["atla"] == "jal":
        hedef = sonuc                                   # pc + imm
    elif s["atla"] == "jalr":
        hedef = sonuc & ~1                              # rs1 + imm, en sağ bit 0
    return sonuc, hedef


# ------------------------------------------------------------------ çalıştırma sonucu
# NE İŞE YARAR: Bir çalıştırmanın özeti: son yazmaçlar, çevrim, komut sayısı, CPI, komut dağılımı.
# KULLANAN: testler.  İLERİDE: servis (cevrim_sayisi, Adım 7), benchmark (Adım 11).
@dataclass
class Sonuc:
    yazmaclar: list
    pc: int
    cevrim: int
    komut_sayisi: int
    neden: str                       # "ecall" | istisna açıklaması
    dagilim: Counter = field(default_factory=Counter)
    bekleme: int = 0                 # boru hattı: veri çakışması yüzünden beklenen çevrim (Adım 6)
    bosaltma: int = 0                # boru hattı: alınan dallanma/atlamada çöpe giden çevrim (Adım 6)
    iz: list = None                  # boru hattı: her çevrimde hangi aşamada hangi komut (Adım 6)
    tahmin: dict = None              # boru hattı: tahmin yöntemi, koşullu dallanma, yanlış tahmin, isabet (Adım 8)
    ek_cevrim: int = 0               # noron'un ilk çevrimden sonraki çevrimleri
    bellek_okuma: int = 0            # veri belleğinden okuma (yükleme komutları + noron'un paketleri)
    bellek_yazma: int = 0            # veri belleğine yazma
    agirlik_okuma: int = 0           # noron'un kendi ağırlık belleğinden okuma

    @property
    def cpi(self) -> float:
        return self.cevrim / self.komut_sayisi if self.komut_sayisi else 0.0


# ------------------------------------------------------------------ çekirdek
# NE İŞE YARAR: Tek çevrimli işlemci: 32 yazmaç, pc, Harvard bellek; komutları ecall'a kadar çalıştırır.
#   agirlik: nöronun ağırlık belleği; verilmezse boş açılır. Çağrılar arasında korunsun isteniyorsa dışarıdan verilir.
# KULLANAN: testler, komut satırı.  İLERİDE: Adım 6'daki boru hattı aynı çözücüyü ve ALU'yu kullanır.
class Cekirdek:
    def __init__(self, program: Program, ayarlar: dict = None, ks: dict = None, agirlik: AgirlikBellegi = None):
        ay = ayarlar or ayarlar_yukle()
        self.en_fazla_cevrim = ay["en_fazla_cevrim"]
        self.komut = KomutBellegi(program.komutlar, ay["bellek"]["komut_bellegi_bayt"])
        self.veri = VeriBellegi(ay["bellek"]["veri_bellegi_bayt"], bytes(program.veri))
        self.tablo = cozme_tablosu(ks or komut_seti_yukle())
        self.x = [0] * 32               # yazmaçlar; x[0] her zaman 0
        self.pc = 0
        self.cevrim = 0
        self.komut_sayisi = 0
        self.dagilim = Counter()
        self.ek_cevrim = 0
        self.bellek_okuma = self.bellek_yazma = 0
        self.agirlik = agirlik or AgirlikBellegi(ay["noron"]["agirlik_bellegi_bayt"])
        self.noron = SatirNoronu(self.veri, self.agirlik, ay["noron"]["uzunluk"])

    # NE İŞE YARAR: ID aşaması (ortak fonksiyona yönlendirir).
    def cozumle(self, k: int) -> tuple:
        return cozumle(self.tablo, k, self.pc)

    # NE İŞE YARAR: TEK ÇEVRİM: bir komutu IF→ID→EX→MEM→WB boyunca çalıştırır. ecall'da False döner.
    def adim(self) -> bool:
        pc = self.pc
        k = self.komut.getir(pc)                                          # IF
        ad, a, s = self.cozumle(k)                                        # ID
        self.cevrim += 1
        self.komut_sayisi += 1
        self.dagilim[ad] += 1
        if ad == "ecall":
            return False
        r1, r2 = self.x[a["rs1"]], self.x[a["rs2"]]
        if ad == "noron":                                                 # çok çevrimli: birim bitene kadar
            self.noron.basla(r1, r2, pc)
            while not self.noron.bitti:
                self.noron.ilerle()
                self.cevrim += 1
                self.ek_cevrim += 1
            if a["rd"] != 0:
                self.x[a["rd"]] = self.noron.toplam
            self.pc = isaretsiz32(pc + 4)
            return True
        sonuc, hedef = yurut(ad, a, s, pc, r1, r2)                        # EX

        okunan = None                                                     # MEM
        if s["oku"]:
            boy, isaretli = BOY[ad]
            okunan = self.veri.oku(sonuc, boy, isaretli, pc)
            self.bellek_okuma += 1
        elif s["yazb"]:
            self.veri.yaz(sonuc, BOY[ad][0], r2, pc)
            self.agirlik.yansit(sonuc, BOY[ad][0], r2)
            self.bellek_yazma += 1

        if s["yaz"] and a["rd"] != 0:                                     # WB (x0'a yazılmaz)
            self.x[a["rd"]] = {"alu": sonuc, "bellek": okunan, "pc+4": sar32(pc + 4)}[s["kaynak"]]
        self.pc = isaretsiz32(pc + 4 if hedef is None else hedef)         # sonraki pc
        return True

    # NE İŞE YARAR: ecall'a ya da bir istisnaya kadar çalıştırır; özet döndürür.
    def calistir(self) -> Sonuc:
        neden = "ecall"
        try:
            while self.adim():
                if self.cevrim >= self.en_fazla_cevrim:
                    raise Istisna(f"çevrim sınırı aşıldı ({self.en_fazla_cevrim}); sonsuz döngü?", self.pc)
        except Istisna as e:
            neden = str(e)
        return Sonuc(list(self.x), self.pc, self.cevrim, self.komut_sayisi, neden, self.dagilim,
                     ek_cevrim=self.ek_cevrim, bellek_okuma=self.bellek_okuma + self.noron.okuma,
                     bellek_yazma=self.bellek_yazma, agirlik_okuma=self.noron.okuma)
