# B2 · Ders 2 — Dizinin i'nci elemanını okuma
# Kullanıcıdan bir indeks alır, skorlar dizisindeki o elemanı yazdırır.

.data
skorlar: .word 50, 20, 80, 10, 65     # 5 eleman, her biri 4 byte

.text
main:
    # 1) Kullanıcıdan indeks al
    li   a7, 5             # servis 5: klavyeden tam sayı oku
    ecall                  # girilen sayı a0'a geldi
    mv   t1, a0            # t1 <- indeks (a0 birazdan başka işe yarayacak)

    # 2) Elemanın adresini hesapla ve oku
    la   t0, skorlar       # t0 <- dizinin başlangıç ADRESİ
    slli t2, t1, 2         # t2 <- indeks × 4  (her eleman 4 byte)
    add  t2, t0, t2        # t2 <- başlangıç + indeks×4 = elemanın adresi
    lw   t3, 0(t2)         # t3 <- skorlar[indeks]

    # 3) Skoru yazdır
    mv   a0, t3            # yazdırılacak sayı
    li   a7, 1             # servis 1: tam sayı yazdır
    ecall

    # 4) Programı bitir
    li   a7, 10
    ecall
