# 02 · Dizinin i'nci elemanı — skorlar[2]       (RISC-V · RARS)
# Adres = başlangıç + indeks × 4 hesabı ayrı komutlarla yapılır.

.data
skorlar: .word 50, 20, 80, 10, 65

.text
main:
    la   t0, skorlar       # dizinin başlangıç adresi
    li   t1, 2             # indeks
    slli t2, t1, 2         # indeks × 4
    add  t2, t0, t2        # elemanın adresi
    lw   a0, 0(t2)         # a0 <- skorlar[2] = 80

    li   a7, 1             # yazdır: 80
    ecall
    li   a7, 10
    ecall
