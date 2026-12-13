# 04 · for döngüsü — dizi toplamı, ADRES ilerleterek   (RISC-V · RARS)
# 03 ile aynı iş, daha az komut: her turda 5 komut (beq, lw, add, addi, j)
# 7 → 5 komut: tur başına %29 daha az. Derleyicilerin -O2'de yaptığı optimizasyon.
# Beklenen çıktı: 225

.data
dizi:   .word 50, 20, 80, 10, 65

.text
main:
    la   t0, dizi          # şu anki elemanın adresi
    addi t6, t0, 20        # dizinin sonu: 5 eleman × 4 byte
    li   t3, 0             # toplam
dongu:
    beq  t0, t6, bitti     # sona geldiysek çık
    lw   t5, 0(t0)
    add  t3, t3, t5
    addi t0, t0, 4         # bir sonraki elemana geç (indeks × 4 hesabı yok)
    j    dongu
bitti:
    mv   a0, t3
    li   a7, 1
    ecall
    li   a7, 10
    ecall
