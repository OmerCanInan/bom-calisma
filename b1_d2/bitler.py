def ikilik(sayi):
    return format(sayi & 0xFFFFFFFF, "032b")

print(ikilik(5))
print(ikilik(-5))
print(ikilik(0x006283b3))

def alan_al(sayi, bas, uzunluk):
    maske = (1 << uzunluk) - 1        # örn. uzunluk=5 → 0b11111
    return (sayi >> bas) & maske      # kaydır, sonra maskele

komut = 0x00128293
print("opcode:", alan_al(komut, 0, 7))
print("rd    :", alan_al(komut, 7, 5))
print("rs1   :", alan_al(komut, 15, 5))
print("rs2   :", alan_al(komut, 20, 5))