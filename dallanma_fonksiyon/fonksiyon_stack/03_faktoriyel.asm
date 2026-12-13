# 03 · Özyineleme — faktöriyel(n)                (RISC-V · RARS)
# Run I/O'ya n yaz. Dene: 5 → 120 · 1 → 1 · 10 → 3628800
# RARS'ta izle: her çağrıda sp 8 azalır (yeni çerçeve), dönüşte geri artar.

.text
main:
    li   a7, 5             # n'i oku → a0
    ecall
    jal  ra, fakt          # a0 = fakt(n)
    li   a7, 1
    ecall
    li   a7, 10
    ecall

fakt:                      # a0 = n, sonuç a0'a
    addi sp, sp, -8
    sw   ra, 4(sp)         # dönüş adresini kaydet
    sw   a0, 0(sp)         # n'i kaydet

    li   t0, 2
    blt  a0, t0, taban     # n < 2 ise sonuç 1

    addi a0, a0, -1
    jal  ra, fakt          # a0 = fakt(n - 1)
    lw   t1, 0(sp)         # n'i geri al
    mul  a0, a0, t1        # a0 = n × fakt(n - 1)
    j    cik
taban:
    li   a0, 1
cik:
    lw   ra, 4(sp)
    addi sp, sp, 8
    ret
