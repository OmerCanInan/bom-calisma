# 05 · Fonksiyon çağrısı — kare(7)              (RISC-V · RARS)
# Dönüş adresi bir REGISTER'da (ra) tutulur.

.text
main:
    li   a0, 7             # argüman a0'da
    jal  ra, kare          # ra <- dönüş adresi, kare'ye atla
    li   a7, 1             # a0 = 49, yazdır
    ecall
    li   a7, 10
    ecall

kare:
    mul  a0, a0, a0        # sonuç a0'da döner
    ret                    # pc <- ra
