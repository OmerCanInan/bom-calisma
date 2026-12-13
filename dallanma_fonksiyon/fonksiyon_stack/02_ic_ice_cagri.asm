# 02 · İç içe çağrı — kup(x) = x × kare(x)       (RISC-V · RARS)
# kup başka bir fonksiyon çağırdığı için ra'yı ve x'i STACK'e kaydetmek zorunda.
# RARS'ta izle: sp önce 8 azalır, Data Segment'te (stack bölgesi) ra ve x görünür.
# Beklenen çıktı: 27

.text
main:
    li   a0, 3
    jal  ra, kup
    li   a7, 1             # a0 = 27
    ecall
    li   a7, 10
    ecall

kup:
    addi sp, sp, -8        # stack'te 2 word yer aç
    sw   ra, 4(sp)         # dönüş adresini kaydet (birazdan jal ezecek)
    sw   a0, 0(sp)         # x'i kaydet (kare a0'ı değiştirecek)

    jal  ra, kare          # a0 = x × x   — ra'nın üstüne yazıldı!

    lw   t0, 0(sp)         # x'i geri al
    mul  a0, a0, t0        # a0 = x² × x
    lw   ra, 4(sp)         # main'e dönüş adresini geri al
    addi sp, sp, 8         # yeri geri ver
    ret

kare:
    mul  a0, a0, a0
    ret

# Deney: 'sw ra, 4(sp)' ve 'lw ra, 4(sp)' satırlarını silip çalıştır.
# kup, main'e değil kendi içine döner ve program sonsuz döngüye girer.
