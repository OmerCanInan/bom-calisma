# ============================================================================
# risc_paketli.asm  —  karşılaştırma: paketli okuma, dot4 YOK (Adım 11, organizasyon katmanı)
#
# Python karşılığı: python_siniflandirici.siniflandir()  (skor[k] = Σ w[k][i]·x[i] + sapma[k]; kazanan; puan = risk[kazanan])
#
# Bellek yerleşimi (ayarlar/simulator.json → bellek.veri_yerlesimi; yükleyici doldurur):
#      0  çağrı vektörü   128 × int8
#    256  ağırlıklar      18 × 128 × int8, satır satır
#   2560  sapmalar        18 × int32
#   2688  skorlar         18 × int32        ← program yazar
#   2816  riskler         18 × uint8
#   2880  sonuç           kazanan (int32), puan (int32)   ← program yazar
#
# Fark: lw ile 4 sayı birden okunur (128 okuma → 32), ama işlemcide dot4 olmadığı için
# her bayt kaydırmayla açılır (slli + srai) ve ayrı mul ile çarpılır.
# Soru: paketleme tek başına hızlandırır mı?
# ============================================================================
.text
        li   s0, 256              # ağırlıkların başı
        li   s1, 2560             # sapmaların başı
        li   s2, 2688             # skorların başı
        li   s3, 18               # satır sayısı
        li   s4, -2147483648      # en büyük skor: en küçük 32-bit sayıdan başla
        li   s5, 0                # kazanan
        li   s6, 0                # şimdiki satır

satir:
        lw   t4, 0(s1)            # sapma (şimdi oku, satır sonunda kullan)
        li   t0, 0                # vektörün başı
        addi t5, s0, 128          # bu satırın sonu
        li   a0, 0                # toplam

carp:
        lw   t1, 0(t0)            # x[i..i+3]     (4 sayı, paketli)
        lw   t2, 0(s0)            # w[k][i..i+3]
        addi t0, t0, 4
        addi s0, s0, 4
        slli a1, t1, 24           # bayt 0 en üste
        srai a1, a1, 24           # işaretli olarak aşağı → x[i+0]
        slli a2, t2, 24
        srai a2, a2, 24
        mul  t3, a1, a2
        add  a0, a0, t3
        slli a1, t1, 16           # bayt 1 en üste
        srai a1, a1, 24           # işaretli olarak aşağı → x[i+1]
        slli a2, t2, 16
        srai a2, a2, 24
        mul  t3, a1, a2
        add  a0, a0, t3
        slli a1, t1, 8            # bayt 2 en üste
        srai a1, a1, 24           # işaretli olarak aşağı → x[i+2]
        slli a2, t2, 8
        srai a2, a2, 24
        mul  t3, a1, a2
        add  a0, a0, t3
        srai a1, t1, 24           # bayt 3 zaten en üstte
        srai a2, t2, 24
        mul  t3, a1, a2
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
