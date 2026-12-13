# 05 · Dizideki en büyük skor — döngü + if birlikte   (RISC-V · RARS)
# Beklenen çıktı: 80

.data
dizi:   .word 50, 20, 80, 10, 65

.text
main:
    la   t0, dizi
    lw   t1, 0(t0)         # en büyük = dizi[0]
    li   t2, 1             # i = 1
    li   t3, 5             # n = 5
dongu:
    bge  t2, t3, bitti     # i >= n ise çık
    slli t4, t2, 2
    add  t4, t0, t4
    lw   t5, 0(t4)         # t5 <- dizi[i]
    bge  t1, t5, atla      # en büyük >= dizi[i] ise güncelleme yok (TERS koşul)
    mv   t1, t5            # yeni en büyük
atla:
    addi t2, t2, 1         # i++
    j    dongu
bitti:
    mv   a0, t1
    li   a7, 1
    ecall
    li   a7, 10
    ecall
