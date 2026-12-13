# 02 · while döngüsü — can bitene kadar kaç tur?   (RISC-V · RARS)
# can = 100, her tur 15 hasar. while (can > 0) { can -= 15; tur++; }
# Beklenen çıktı: 7   (100 → 85 → 70 → 55 → 40 → 25 → 10 → -5)

.text
main:
    li   t0, 100           # can
    li   t1, 0             # tur sayacı
dongu:
    bge  zero, t0, bitti   # 0 >= can ise (can <= 0) döngüden çık  ← kontrol başta
    addi t0, t0, -15       # can -= 15   (subi yok, negatif sabit ekleniyor)
    addi t1, t1, 1         # tur++
    j    dongu             # başa dön
bitti:
    mv   a0, t1            # yazdır: 7
    li   a7, 1
    ecall
    li   a7, 10
    ecall
