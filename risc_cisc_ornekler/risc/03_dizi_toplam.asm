# 03 · Dizi toplamı — for döngüsü               (RISC-V · RARS)
# Her turda 7 komut: bge, slli, add, lw, add, addi, j

.data
dizi:   .word 50, 20, 80, 10, 65

.text
main:
    la   t0, dizi          # başlangıç adresi
    li   t1, 0             # i = 0
    li   t2, 5             # n = 5
    li   t3, 0             # toplam = 0
dongu:
    bge  t1, t2, bitti     # i >= n ise çık
    slli t4, t1, 2         # i × 4
    add  t4, t0, t4        # dizi[i]'nin adresi
    lw   t5, 0(t4)         # dizi[i]
    add  t3, t3, t5        # toplam += dizi[i]
    addi t1, t1, 1         # i++
    j    dongu
bitti:
    mv   a0, t3            # yazdır: 225
    li   a7, 1
    ecall
    li   a7, 10
    ecall
