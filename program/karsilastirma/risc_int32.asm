# ============================================================================
# risc_int32.asm  —  karşılaştırma: RISC sürümü, veriler int32 (Adım 11, veri katmanı)
#
# Python karşılığı: python_siniflandirici.siniflandir()  (skor[k] = Σ w[k][i]·x[i] + sapma[k]; kazanan; puan = risk[kazanan])
#
# Fark: vektör ve ağırlıklar 1 yerine 4 bayt (aynı sayılar, işaret genişletilmiş).
# Bellek yerleşimi (benchmark yükleyicisi doldurur; int8 alanlarıyla çakışmasın diye yukarıda):
#   4096  çağrı vektörü   128 × int32      (512 bayt)
#   8192  ağırlıklar      18 × 128 × int32 (9216 bayt)
#   2560 sapmalar, 2688 skorlar, 2816 riskler, 2880 sonuç: değişmedi
# lb yerine lw, göstergeler 4'er artar; komut sayısı RISC ile aynı.
# ============================================================================
.text
        li   s0, 8192             # ağırlıkların başı (int32)
        li   s1, 2560             # sapmaların başı
        li   s2, 2688             # skorların başı
        li   s3, 18               # satır sayısı
        li   s4, -2147483648      # en büyük skor: en küçük 32-bit sayıdan başla
        li   s5, 0                # kazanan
        li   s6, 0                # şimdiki satır

satir:
        lw   t4, 0(s1)            # sapma (şimdi oku, satır sonunda kullan)
        li   t0, 4096             # vektörün başı (int32)
        addi t5, s0, 512          # bu satırın sonu (128 × 4 bayt)
        li   a0, 0                # toplam

carp:
        lw   t1, 0(t0)            # x[i]      (int32)
        lw   t2, 0(s0)            # w[k][i]   (int32)
        addi t0, t0, 4
        addi s0, s0, 4
        mul  t3, t1, t2
        add  a0, a0, t3
        bne  s0, t5, carp

        add  a0, a0, t4           # + sapma → skor[k]
        sw   a0, 0(s2)
        ble  a0, s4, kucuk        # skor ≤ en büyük ise atla (eşitlikte ilk kalır)
        mv   s4, a0
        mv   s5, s6
kucuk:
        addi s1, s1, 4
        addi s2, s2, 4
        addi s6, s6, 1
        addi s3, s3, -1
        bnez s3, satir

        # puan = risk[kazanan]
        li   t0, 2816
        add  t0, t0, s5
        lbu  t1, 0(t0)
        li   t2, 2880
        sw   s5, 0(t2)            # kazanan
        sw   t1, 4(t2)            # puan

        li   a7, 10               # RARS için "programı bitir"; bizim simülatör a7'ye bakmaz
        ecall
