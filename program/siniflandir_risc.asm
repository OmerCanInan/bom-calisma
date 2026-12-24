# ============================================================================
# siniflandir_risc.asm  —  AI-6 sınıflandırıcısı, RISC sürümü (Adım 7)
#
# Python karşılığı: python_siniflandirici.siniflandir()
#   skor[k] = Σ agirlik[k][i] · x[i] + sapma[k]      (k = 0..17, i = 0..127)
#   kazanan = en büyük skor (eşitlikte küçük indeks)
#   puan    = risk[kazanan]       (kaydırma 0'da beklenen risk = kazananın riski)
#
# Bellek yerleşimi (ayarlar/simulator.json → bellek.veri_yerlesimi; yükleyici doldurur):
#      0  çağrı vektörü   128 × int8
#    256  ağırlıklar      18 × 128 × int8, satır satır
#   2560  sapmalar        18 × int32
#   2688  skorlar         18 × int32        ← program yazar
#   2816  riskler         18 × uint8
#   2880  sonuç           kazanan (int32), puan (int32)   ← program yazar
#
# Yazmaçlar:
#   s0 ağırlık göstergesi (satırdan satıra kendiliğinden ilerler)
#   s1 sapma göstergesi   s2 skor göstergesi   s3 kalan satır
#   s4 en büyük skor      s5 kazanan indeks    s6 şimdiki indeks
#   t0 vektör göstergesi  t5 satır sonu        a0 toplam
#
# Boru hattı için sıralama: lb ile mul arasına iki bağımsız komut (addi) konur;
# böylece load-use beklemesi olmaz. Sapma satır başında okunur (kullanımından çok önce).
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
        lb   t1, 0(t0)            # x[i]
        lb   t2, 0(s0)            # w[k][i]
        addi t0, t0, 1
        addi s0, s0, 1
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
