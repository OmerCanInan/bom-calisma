# 01 · Yaprak fonksiyon — kare(7)               (RISC-V · RARS)
# Başka fonksiyon çağırmadığı için ra'yı kaydetmesine gerek yok.
# RARS'ta izle: jal'dan sonra ra = jal'ın bir altındaki satırın adresi.
# Beklenen çıktı: 49

.text
main:
    li   a0, 7             # argüman a0'da
    jal  ra, kare          # ra <- dönüş adresi, kare'ye atla
    li   a7, 1             # dönüldü: a0 = 49
    ecall
    li   a7, 10
    ecall

kare:
    mul  a0, a0, a0        # sonuç a0'da döner
    ret                    # pc <- ra
