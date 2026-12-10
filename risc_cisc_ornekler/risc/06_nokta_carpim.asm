# 06 · Nokta çarpım — benzerlik = Σ v[i] × w[i]   (RISC-V · RARS)
# Projenin anlam aramasındaki asıl hesap. Eleman başına 9 komut:
# beqz, lw, lw, mul, add, addi, addi, addi, j
# Planlanan RMAC komutu: 4 eleman için 1 komut.

.data
v:      .word 3, 1, 4, 2         # çağrının vektörü
w:      .word 10, 20, 5, 15      # olay örneğinin vektörü

.text
main:
    la   t0, v
    la   t1, w
    li   t2, 4             # kalan eleman sayısı
    li   t3, 0             # toplam
dongu:
    beqz t2, bitti
    lw   t4, 0(t0)         # v[i]
    lw   t5, 0(t1)         # w[i]
    mul  t6, t4, t5        # v[i] × w[i]
    add  t3, t3, t6        # toplam += ...
    addi t0, t0, 4         # sonraki v
    addi t1, t1, 4         # sonraki w
    addi t2, t2, -1        # sayaç--
    j    dongu
bitti:
    mv   a0, t3            # yazdır: 100
    li   a7, 1
    ecall
    li   a7, 10
    ecall
