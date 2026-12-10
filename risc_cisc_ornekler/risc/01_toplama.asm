# 01 · Toplama — skor = skor + bonus            (RISC-V · RARS)
# Load/store mimarisi: bellekten oku → register'da işle → belleğe yaz.

.data
skor:   .word 120
bonus:  .word 30

.text
main:
    la   t0, skor          # t0 <- skor'un ADRESİ (gerçekte 2 komut: auipc + addi)
    lw   t1, 0(t0)         # t1 <- skor   (120)
    lw   t2, 4(t0)         # t2 <- bonus  (30)
    add  t1, t1, t2        # t1 <- skor + bonus
    sw   t1, 0(t0)         # skor <- t1   (150)

    mv   a0, t1            # yazdır: 150
    li   a7, 1
    ecall
    li   a7, 10            # bitir
    ecall
