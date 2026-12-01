def alan_al(sayi, bas, uzunluk):
    maske = (1 << uzunluk) - 1
    return (sayi >> bas) & maske

FORMATLAR = {51: "R", 19: "I", 3: "I-load", 35: "S", 99: "B",
             55: "U", 23: "U", 111: "J", 115: "I-sistem"}

def format_bul(komut):
    return FORMATLAR.get(alan_al(komut, 0, 7), "bilinmiyor")

def coz(komut):                              # ← tip parametresi kalktı
    tip = format_bul(komut)                  # ← tipi kendisi buluyor
    if tip == "R":
        rd = alan_al(komut, 7, 5)
        rs1 = alan_al(komut, 15, 5)
        rs2 = alan_al(komut, 20, 5)
        return f"{tip:<7} rd={rd} rs1={rs1} rs2={rs2}"     # ← print yerine metin döndürüyor
    elif tip in ("I", "I-load"):             # ← lw de bu dala giriyor
        rd = alan_al(komut, 7, 5)
        rs1 = alan_al(komut, 15, 5)
        sabit = alan_al(komut, 20, 12)
        return f"{tip:<7} rd={rd} rs1={rs1} sabit={sabit}"
    elif tip == "S":
        rs1 = alan_al(komut, 15, 5)
        rs2 = alan_al(komut, 20, 5)
        alt = alan_al(komut, 7, 5)
        ust = alan_al(komut, 25, 7)
        sabit = (ust << 5) | alt             # ← toplama değil: kaydır ve birleştir
        return f"{tip:<7} rs1={rs1} rs2={rs2} sabit={sabit}"
    return f"{tip:<7} (henüz desteklenmiyor)"   # ← tanınmayan formatlar için

for k in [0x006283b3, 0x00128293, 0x000e2283, 0x007e2023, 0x027e2423]:
    print(f"{hex(k):<11}", coz(k))           # ← 5 komutun hepsi