"""Assembler: RISC-V assembly metnini 32-bit makine koduna çevirir (Adım 4).

Akıştaki yeri:
  program/*.asm ──[assembler]──► komut kelimeleri + veri baytları ──► simülatör (Adım 5)

İki geçiş:
  1. geçiş: satırları oku, etiketlerin adreslerini bul, sözde komutları aç (adresler belli olur)
  2. geçiş: her komutu bit alanlarına yerleştir (etiketler artık biliniyor)

Komut kodlamaları ayarlar/komut_seti.json'dan okunur; sonuç RARS ile birebir karşılaştırılır
(tests/test_assembler.py).

Bellek (Harvard taslağı): komutlar ve veri AYRI belleklerde, ikisi de 0 adresinden başlar.

Çalıştırma:  uv run python -m bom_calisma.assembler program/deneme.asm
"""

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
KOMUT_SETI = KOK / "ayarlar" / "komut_seti.json"
KOMUT_BASLANGIC = 0
VERI_BASLANGIC = 0

# Yazmaç adları: x0..x31 ve RISC-V'nin takma adları (ABI adları)
YAZMACLAR = {f"x{i}": i for i in range(32)}
YAZMACLAR.update({"zero": 0, "ra": 1, "sp": 2, "gp": 3, "tp": 4, "fp": 8})
YAZMACLAR.update({f"t{i}": n for i, n in enumerate([5, 6, 7, 28, 29, 30, 31])})
YAZMACLAR.update({f"s{i}": n for i, n in enumerate([8, 9] + list(range(18, 28)))})
YAZMACLAR.update({f"a{i}": 10 + i for i in range(8)})

ETIKET = re.compile(r"^([A-Za-z_][\w.]*)\s*:\s*(.*)$")
BELLEK_ISLENENI = re.compile(r"^(.*)\((\w+)\)$")          # 8(sp) → ("8", "sp")
HI_LO = re.compile(r"^%(hi|lo)\((\w[\w.]*)\)$")            # %hi(etiket), %lo(etiket)


# NE İŞE YARAR: Hatalı satırı numarasıyla bildirir ("12. satır: bilinmeyen komut 'ad'").
# KULLANAN: bütün assembler fonksiyonları.
class AssemblerHatasi(Exception):
    def __init__(self, satir_no: int, mesaj: str):
        super().__init__(f"{satir_no}. satır: {mesaj}")
        self.satir_no, self.mesaj = satir_no, mesaj


# NE İŞE YARAR: Assembler'ın çıktısı. Simülatör bunu belleğe yükler.
# KULLANAN: simülatör (Adım 5), görüntüleyici (Adım 11; kaynak satırları için).
@dataclass
class Program:
    komutlar: list = field(default_factory=list)      # 32-bit makine kodları, adres = 4 × sıra
    veri: bytearray = field(default_factory=bytearray)
    etiketler: dict = field(default_factory=dict)      # ad → adres
    kaynak: list = field(default_factory=list)         # her komut için (satır no, asıl satır)


# NE İŞE YARAR: komut_seti.json'daki komutları "ad → tanım" sözlüğüne çevirir.
#   ozel=True (varsayılan): bizim eklediğimiz dot4 ve vdotm de dahil (Adım 9).
#   ozel=False: yalnızca standart RV32I + mul (RARS karşılaştırması için).
# KULLANAN: cevir, simülatör, testler.
def komut_seti_yukle(dosya: Path = KOMUT_SETI, ozel: bool = True) -> dict:
    d = json.loads(dosya.read_text(encoding="utf-8"))
    return {k["ad"]: k for k in d["temel"] + (d.get("ozel", []) if ozel else [])}


# ------------------------------------------------------------------ küçük okuyucular
# NE İŞE YARAR: "t0", "x5" gibi bir yazmaç adını numarasına çevirir.
def yazmac(ad: str, satir_no: int) -> int:
    if ad.lower() not in YAZMACLAR:
        raise AssemblerHatasi(satir_no, f"bilinmeyen yazmaç '{ad}'")
    return YAZMACLAR[ad.lower()]


# NE İŞE YARAR: "42", "-8", "0x1F", "0b101" gibi bir sayıyı okur.
def sayi(metin: str, satir_no: int) -> int:
    try:
        return int(metin, 0)
    except ValueError:
        raise AssemblerHatasi(satir_no, f"sayı bekleniyordu, '{metin}' geldi") from None


# NE İŞE YARAR: 32-bit değeri lui + addi için üst 20 ve alt 12 bit olarak böler.
#   addi alt 12 biti İŞARETLİ eklediği için alt kısım negatifse üst kısım 1 artırılır.
#   örnek: 0x12345FFF → üst 0x12346, alt −1   (0x12346000 − 1 = 0x12345FFF)
def ust_alt(deger: int) -> tuple:
    deger &= 0xFFFFFFFF
    ust = ((deger + 0x800) >> 12) & 0xFFFFF
    alt = deger & 0xFFF
    return ust, alt - 0x1000 if alt >= 0x800 else alt


# NE İŞE YARAR: Bir değerin bit genişliğine sığıp sığmadığını kontrol eder.
def sigdir(deger: int, alt: int, ust: int, ne: str, satir_no: int) -> int:
    if not alt <= deger <= ust:
        raise AssemblerHatasi(satir_no, f"{ne} {deger} sınırın dışında ({alt}..{ust})")
    return deger


# ------------------------------------------------------------------ 1. geçiş: sözde komutlar
# NE İŞE YARAR: Sözde komutu (li, mv, j, ret…) gerçek komutlara açar.
#   Boyut 1. geçişte belli olmalı; bu yüzden li için sayı hemen okunur, la her zaman 2 komuttur.
def sozde_ac(ad: str, isl: list, satir_no: int) -> list:
    def say(n):
        if len(isl) != n:
            raise AssemblerHatasi(satir_no, f"'{ad}' {n} işlenen ister, {len(isl)} geldi")

    if ad == "nop":
        say(0); return [("addi", ["x0", "x0", "0"])]
    if ad == "mv":
        say(2); return [("add", [isl[0], "x0", isl[1]])]     # RARS böyle açıyor (addi rd, rs, 0 da olurdu)
    if ad == "not":
        say(2); return [("xori", [isl[0], isl[1], "-1"])]
    if ad == "neg":
        say(2); return [("sub", [isl[0], "x0", isl[1]])]
    if ad == "li":
        say(2)
        deger = sayi(isl[1], satir_no)
        sigdir(deger, -2**31, 2**32 - 1, "li değeri", satir_no)
        if -2048 <= deger <= 2047:
            return [("addi", [isl[0], "x0", str(deger)])]
        ust, alt = ust_alt(deger)
        return [("lui", [isl[0], str(ust)]), ("addi", [isl[0], isl[0], str(alt)])]
    if ad == "la":   # Harvard: veri adresi mutlak (lui + addi)
        say(2); return [("lui", [isl[0], f"%hi({isl[1]})"]), ("addi", [isl[0], isl[0], f"%lo({isl[1]})"])]
    if ad == "j":
        say(1); return [("jal", ["x0", isl[0]])]
    if ad == "jal" and len(isl) == 1:
        return [("jal", ["ra", isl[0]])]
    if ad == "jr":
        say(1); return [("jalr", ["x0", isl[0], "0"])]
    if ad == "jalr" and len(isl) == 1:
        return [("jalr", ["ra", isl[0], "0"])]
    if ad == "ret":
        say(0); return [("jalr", ["x0", "ra", "0"])]
    if ad == "beqz":
        say(2); return [("beq", [isl[0], "x0", isl[1]])]
    if ad == "bnez":
        say(2); return [("bne", [isl[0], "x0", isl[1]])]
    if ad == "bgt":
        say(3); return [("blt", [isl[1], isl[0], isl[2]])]
    if ad == "ble":
        say(3); return [("bge", [isl[1], isl[0], isl[2]])]
    return [(ad, isl)]                                   # sözde değil, olduğu gibi


# ------------------------------------------------------------------ 2. geçiş: bit alanları
# NE İŞE YARAR: Bir sayının, etiketin ya da %hi/%lo(etiket) ifadesinin değerini bulur.
def deger_bul(metin: str, etiketler: dict, satir_no: int) -> int:
    m = HI_LO.match(metin)
    if m:
        ust, alt = ust_alt(etiket_adresi(m.group(2), etiketler, satir_no))
        return ust if m.group(1) == "hi" else alt
    if re.match(r"^[A-Za-z_]", metin):                  # harfle başlıyorsa sayı değil, etikettir
        return etiket_adresi(metin, etiketler, satir_no)
    return sayi(metin, satir_no)


def etiket_adresi(ad: str, etiketler: dict, satir_no: int) -> int:
    if ad not in etiketler:
        raise AssemblerHatasi(satir_no, f"tanımsız etiket '{ad}'")
    return etiketler[ad]


# NE İŞE YARAR: "imm(rs1)" biçimindeki bellek işlenenini (sayı, yazmaç) olarak ayırır.
def bellek_islenen(metin: str, etiketler: dict, satir_no: int) -> tuple:
    m = BELLEK_ISLENENI.match(metin.replace(" ", ""))
    if not m:
        raise AssemblerHatasi(satir_no, f"'sayı(yazmaç)' bekleniyordu, '{metin}' geldi")
    imm = deger_bul(m.group(1), etiketler, satir_no) if m.group(1) else 0
    return imm, yazmac(m.group(2), satir_no)


# NE İŞE YARAR: ASIL İŞ: tek bir gerçek komutu 32-bit makine koduna çevirir.
#   Her biçimde alanlar soldan sağa (31. bitten 0. bite) komut_seti.json'daki "bicimler" sırasıyla dizilir.
# KULLANAN: cevir (2. geçiş).
def kodla(ad: str, isl: list, pc: int, etiketler: dict, ks: dict, satir_no: int) -> int:
    if ad not in ks:
        raise AssemblerHatasi(satir_no, f"bilinmeyen komut '{ad}'")
    t = ks[ad]
    op = int(t["opcode"], 2)
    f3 = int(t.get("funct3", "0"), 2)
    f7 = int(t.get("funct7", "0"), 2)
    bicim = t["bicim"]

    def say(n):
        if len(isl) != n:
            raise AssemblerHatasi(satir_no, f"'{ad}' {n} işlenen ister, {len(isl)} geldi")

    def y(i):
        return yazmac(isl[i], satir_no)

    if bicim == "R":                                       # add rd, rs1, rs2
        say(3)
        return (f7 << 25) | (y(2) << 20) | (y(1) << 15) | (f3 << 12) | (y(0) << 7) | op

    if bicim == "I":
        if ad == "ecall":
            say(0)
            return op
        if ad in ("slli", "srli", "srai"):                 # slli rd, rs1, kaydırma (0..31)
            say(3)
            kay = sigdir(deger_bul(isl[2], etiketler, satir_no), 0, 31, "kaydırma", satir_no)
            imm = (f7 << 5) | kay
            rd, rs1 = y(0), y(1)
        elif op == 0b0000011 or (ad == "jalr" and len(isl) == 2):   # lw rd, imm(rs1)
            say(2)
            rd = y(0)
            imm, rs1 = bellek_islenen(isl[1], etiketler, satir_no)
        else:                                              # addi rd, rs1, imm  /  jalr rd, rs1, imm
            say(3)
            rd, rs1 = y(0), y(1)
            imm = deger_bul(isl[2], etiketler, satir_no)
        sigdir(imm, -2048, 2047, "sayı", satir_no)
        return ((imm & 0xFFF) << 20) | (rs1 << 15) | (f3 << 12) | (rd << 7) | op

    if bicim == "S":                                       # sw rs2, imm(rs1)
        say(2)
        imm, rs1 = bellek_islenen(isl[1], etiketler, satir_no)
        sigdir(imm, -2048, 2047, "sayı", satir_no)
        imm &= 0xFFF
        return ((imm >> 5) << 25) | (y(0) << 20) | (rs1 << 15) | (f3 << 12) | ((imm & 0x1F) << 7) | op

    if bicim == "B":                                       # beq rs1, rs2, etiket
        say(3)
        fark = (etiketler[isl[2]] - pc) if isl[2] in etiketler else deger_bul(isl[2], etiketler, satir_no)
        sigdir(fark, -4096, 4094, "dallanma uzaklığı", satir_no)
        if fark % 2:
            raise AssemblerHatasi(satir_no, "dallanma uzaklığı çift olmalı")
        i = fark & 0x1FFF
        return (((i >> 12) & 1) << 31) | (((i >> 5) & 0x3F) << 25) | (y(1) << 20) | (y(0) << 15) \
            | (f3 << 12) | (((i >> 1) & 0xF) << 8) | (((i >> 11) & 1) << 7) | op

    if bicim == "U":                                       # lui rd, imm20
        say(2)
        imm = sigdir(deger_bul(isl[1], etiketler, satir_no), 0, 0xFFFFF, "üst sayı", satir_no)
        return (imm << 12) | (y(0) << 7) | op

    if bicim == "J":                                       # jal rd, etiket
        say(2)
        fark = (etiketler[isl[1]] - pc) if isl[1] in etiketler else deger_bul(isl[1], etiketler, satir_no)
        sigdir(fark, -2**20, 2**20 - 2, "atlama uzaklığı", satir_no)
        if fark % 2:
            raise AssemblerHatasi(satir_no, "atlama uzaklığı çift olmalı")
        i = fark & 0x1FFFFF
        return (((i >> 20) & 1) << 31) | (((i >> 1) & 0x3FF) << 21) | (((i >> 11) & 1) << 20) \
            | (((i >> 12) & 0xFF) << 12) | (y(0) << 7) | op

    raise AssemblerHatasi(satir_no, f"bilinmeyen biçim '{bicim}'")


# ------------------------------------------------------------------ ana fonksiyon
# NE İŞE YARAR: Bütün assembly metnini Program'a çevirir (iki geçiş).
# KULLANAN: tests/test_assembler.py, komut satırı.  İLERİDE: simülatör ve servis (Adım 5–7).
def cevir(metin: str, ks: dict = None) -> Program:
    ks = ks or komut_seti_yukle()
    p = Program()
    bolum = "text"
    bekleyen = []        # (komut adı, işlenenler, adres, satır no, asıl satır)
    sonra_doldur = []    # .word içindeki etiketler: (veri adresi, etiket, satır no)
    asilan = []          # veri bölümünde, bir sonraki veriye bağlanacak etiketler

    def etiket_koy(ad, adres, satir_no):
        if ad in p.etiketler:
            raise AssemblerHatasi(satir_no, f"'{ad}' etiketi iki kez tanımlanmış")
        p.etiketler[ad] = adres

    def veri_hizala(n):
        while len(p.veri) % n:
            p.veri.append(0)
        for ad, satir_no in asilan:
            etiket_koy(ad, VERI_BASLANGIC + len(p.veri), satir_no)
        asilan.clear()

    # ---------- 1. geçiş
    for satir_no, asil in enumerate(metin.splitlines(), 1):
        satir = asil.split("#", 1)[0].strip()
        while (m := ETIKET.match(satir)):
            if bolum == "text":
                etiket_koy(m.group(1), KOMUT_BASLANGIC + 4 * len(bekleyen), satir_no)
            else:
                asilan.append((m.group(1), satir_no))
            satir = m.group(2).strip()
        if not satir:
            continue

        parca = satir.split(None, 1)
        ad = parca[0].lower()
        isl = [x.strip() for x in parca[1].split(",")] if len(parca) > 1 else []
        if any(x == "" for x in isl):
            raise AssemblerHatasi(satir_no, "boş işlenen (fazladan virgül?)")

        if ad.startswith("."):                                # yönergeler
            if ad in (".text", ".data"):
                bolum = ad[1:]
            elif ad in (".globl", ".global"):
                pass
            elif bolum != "data":
                raise AssemblerHatasi(satir_no, f"'{ad}' yalnızca .data bölümünde kullanılır")
            elif ad in (".word", ".half", ".byte"):
                boy = {".word": 4, ".half": 2, ".byte": 1}[ad]
                veri_hizala(boy)
                for x in isl:
                    if boy == 4 and re.match(r"^[A-Za-z_]", x):     # etiket: değeri 2. geçişte yazılır
                        sonra_doldur.append((len(p.veri), x, satir_no))
                        deger = 0
                    else:
                        deger = sigdir(sayi(x, satir_no), -2**(8 * boy - 1), 2**(8 * boy) - 1, ad, satir_no)
                    p.veri += (deger & (2**(8 * boy) - 1)).to_bytes(boy, "little")
            elif ad == ".space":
                veri_hizala(1)
                p.veri += bytes(sigdir(sayi(isl[0], satir_no), 0, 1 << 20, ".space", satir_no))
            elif ad == ".align":
                veri_hizala(2 ** sigdir(sayi(isl[0], satir_no), 0, 12, ".align", satir_no))
            else:
                raise AssemblerHatasi(satir_no, f"bilinmeyen yönerge '{ad}'")
            continue

        if bolum != "text":
            raise AssemblerHatasi(satir_no, f"komut .data bölümünde olamaz: '{ad}'")
        for gercek_ad, gercek_isl in sozde_ac(ad, isl, satir_no):
            bekleyen.append((gercek_ad, gercek_isl, KOMUT_BASLANGIC + 4 * len(bekleyen), satir_no, asil.strip()))

    veri_hizala(1)   # dosya sonunda bekleyen veri etiketleri

    # ---------- 2. geçiş
    for ad, isl, pc, satir_no, asil in bekleyen:
        p.komutlar.append(kodla(ad, isl, pc, p.etiketler, ks, satir_no))
        p.kaynak.append((satir_no, asil))
    for adres, etiket, satir_no in sonra_doldur:
        p.veri[adres:adres + 4] = etiket_adresi(etiket, p.etiketler, satir_no).to_bytes(4, "little")
    return p


# NE İŞE YARAR: Programı "adres | makine kodu | satır" listesi olarak yazar (okumak ve hata ayıklamak için).
# KULLANAN: komut satırı.
def listele(p: Program) -> str:
    satirlar = []
    for i, (kod, (satir_no, asil)) in enumerate(zip(p.komutlar, p.kaynak)):
        satirlar.append(f"{KOMUT_BASLANGIC + 4 * i:#06x}  {kod:08x}  {satir_no:4}  {asil}")
    satirlar.append(f"-- {len(p.komutlar)} komut, {len(p.veri)} bayt veri")
    return "\n".join(satirlar)


def main() -> None:
    if len(sys.argv) != 2:
        print("Kullanım: python -m bom_calisma.assembler dosya.asm")
        sys.exit(2)
    dosya = Path(sys.argv[1])
    if not dosya.is_file():
        print(f"HATA: '{dosya}' bulunamadı")
        sys.exit(1)
    try:
        print(listele(cevir(dosya.read_text(encoding="utf-8"))))
    except AssemblerHatasi as e:
        print("HATA:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
