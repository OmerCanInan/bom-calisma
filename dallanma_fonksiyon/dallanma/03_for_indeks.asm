# 03 · for döngüsü — dizi toplamı, İNDEKS ile      (RISC-V · RARS)
# for (i = 0; i < 5; i++) toplam += dizi[i];
# Her turda 7 komut: bge, slli, add, lw, add, addi, j
# Beklenen çıktı: 225

.data
dizi:   .word 50, 20, 80, 10, 65

.text
main:
    la   t0, dizi          # 1. başlangıç
    li   t1, 0             #    i = 0
    li   t2, 5             #    n = 5
    li   t3, 0             #    toplam = 0
dongu:
    bge  t1, t2, bitti     # 2. kontrol: i >= n ise çık
    slli t4, t1, 2         # 3. gövde: i × 4
    add  t4, t0, t4        #    dizi[i]'nin adresi
    lw   t5, 0(t4)
    add  t3, t3, t5        #    toplam += dizi[i]
    addi t1, t1, 1         # 4. artırma: i++
    j    dongu             #    geri dön
bitti:
    mv   a0, t3
    li   a7, 1
    ecall
    li   a7, 10
    ecall
