# 01 · if / else if / else — puandan renk     (RISC-V · RARS)
# Puan >= 75 → 2 (KIRMIZI), 45–74 → 1 (TURUNCU), < 45 → 0 (SARI)
# Çalıştırınca Run I/O'ya bir puan yaz, Enter'a bas.

.text
main:
    li   a7, 5             # klavyeden puan oku
    ecall
    mv   t0, a0            # t0 <- puan

    li   t1, 75
    bge  t0, t1, kirmizi   # puan >= 75 ise KIRMIZI'ya atla
    li   t1, 45
    bge  t0, t1, turuncu   # puan >= 45 ise TURUNCU'ya atla
    li   a0, 0             # hiçbiri tutmadı: SARI
    j    yaz               # diğer blokların üstünden atla

kirmizi:
    li   a0, 2
    j    yaz
turuncu:
    li   a0, 1             # j gerekmez: hemen altı zaten 'yaz'

yaz:
    li   a7, 1             # renk kodunu yazdır
    ecall
    li   a7, 10
    ecall

# Dene: 81 → 2 · 60 → 1 · 30 → 0
# Dikkat: 'j yaz' satırlarını silersen program alttaki bloklara "düşer" ve yanlış sonuç verir.
