# 04 · if / else — skor >= 75 ise KIRMIZI (2), değilse 1   (RISC-V · RARS)
# Dallanma komutu karşılaştırmayı kendisi yapar; koşulun TERSİ yazılır.

.data
skor:   .word 81

.text
main:
    la   t0, skor
    lw   t0, 0(t0)         # t0 <- 81
    li   t1, 75
    blt  t0, t1, degil     # skor < 75 ise else'e atla
    li   a0, 2             # then: KIRMIZI
    j    son
degil:
    li   a0, 1             # else
son:
    li   a7, 1             # yazdır: 2
    ecall
    li   a7, 10
    ecall
