# ============================================================================
# siniflandir_hibrit_acik.asm  —  HİBRİT sürüm, iç döngü 4 kat açılmış (Adım 11)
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
# Hibrit programın aynısı; tek fark iç döngü (assembly katmanı: döngü açma / unrolling).
#   Hibrit:  bir turda 1 paket (4 sayı)  → satır başına 32 tur × 7 komut = 224 komut
#   Açık:    bir turda 4 paket (16 sayı) → satır başına  8 tur × 19 komut = 152 komut
# Kazanç nereden: gösterge artırma (addi ×2) ve dallanma (bne) 4 pakette bir yapılır.
# Ek yazmaçlar: a1–a6 (paketler), t6 (ikinci sonuç). a7 yalnızca en sonda kullanılır.
# Servis bu programı kullanmaz (sözleşmede yok); benchmark ve rapor içindir.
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
        lw   t1, 0(t0)            # x[i..i+3]
        lw   t2, 0(s0)            # w[k][i..i+3]
        lw   a1, 4(t0)            # x[i+4..i+7]
        lw   a2, 4(s0)
        lw   a3, 8(t0)            # x[i+8..i+11]
        lw   a4, 8(s0)
        lw   a5, 12(t0)           # x[i+12..i+15]
        lw   a6, 12(s0)
        addi t0, t0, 16           # göstergeler bir kez, 16'şar ilerler
        addi s0, s0, 16
        dot4 t3, t1, t2           # yüklemeler en az 2 komut önce bitti → bekleme yok
        add  a0, a0, t3
        dot4 t6, a1, a2           # sonuçlar t3 / t6 dönüşümlü
        add  a0, a0, t6
        dot4 t3, a3, a4
        add  a0, a0, t3
        dot4 t6, a5, a6
        add  a0, a0, t6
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
