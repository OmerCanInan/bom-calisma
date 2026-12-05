.data
sure:   .word 135

.text
main:
    la   t0, sure          # t0 <- sure'nin ADRESİ
    lw   t0, 0(t0)         # t0 <- 135 (adresteki içerik)
    li   t1, 60            # t1 <- 60

    div  t2, t0, t1        # t2 <- 135 / 60 = 2   (dakika)
    rem  t3, t0, t1        # t3 <- 135 % 60 = 15  (saniye)

    mv   a0, t2            # dakikayı yazdır
    li   a7, 1
    ecall

    li   a0, 58            # ':' karakterini yazdır
    li   a7, 11
    ecall

    mv   a0, t3            # saniyeyi yazdır
    li   a7, 1
    ecall

    li   a7, 10            # programı bitir
    ecall