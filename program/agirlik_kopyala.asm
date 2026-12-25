# ============================================================================
# agirlik_kopyala.asm  —  ağırlıkları satır nöronunun belleğine kopyalar (belge 3.7.5)
#
# Açılışta bir kez çalışır. Veri belleğinin ilk 4096 baytına yapılan her yazma nöronun
# belleğine de yansır. Bu yüzden ağırlığı okuyup AYNI yere geri yazmak yeterlidir.
#
#   256 .. 2559   ağırlıklar: 18 × 128 = 2304 bayt = 576 kelime
#
# Yazmaçlar:  t0 adres   t1 son adres   t2 okunan 4 ağırlık
# lw ile sw arasına addi konur: sw, okunan değeri beklemeden kullanır.
# ============================================================================
.text
        li   t0, 256              # ağırlıkların başı
        li   t1, 2560             # ağırlıkların sonu
kopyala:
        lw   t2, 0(t0)            # 4 ağırlık oku
        addi t0, t0, 4
        sw   t2, -4(t0)           # aynı yere yaz → nöronun belleğine de yazılır
        bne  t0, t1, kopyala

        li   a7, 10
        ecall
