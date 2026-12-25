# Verilog işlemci

`src/bom_calisma/simulator/` içindeki 5 aşamalı işlemcinin donanım tarifi. Standart ve dört çarpımlı
programı çalıştırır; satır nöronu (`noron`) yalnızca Python simülatöründedir. Python simülatörü hakemdir:
aynı programda yazmaçlar, bellek ve çevrim sayıları birebir aynı çıkmak zorundadır.

| Dosya | Ne | Python karşılığı |
|---|---|---|
| `rtl/islemci.v` | Boru hattı, yönlendirme, bekleme, boşaltma | `boru_hatti.py` |
| `rtl/cozucu.v` | Kontrol birimi + sabit sayı üreteci | `KONTROL`, `cozumle` |
| `rtl/alu.v`, `rtl/dot4.v`, `rtl/dallanma_kosulu.v` | Hesaplama | `ALU`, `dot4`, `KOSUL` |
| `rtl/yazmac_dosyasi.v` | 32 yazmaç | `x` |
| `rtl/komut_bellegi.v`, `rtl/veri_bellegi.v` | Harvard bellek (blok RAM) | `bellek.py` |
| `rtl/hedef_tamponu.v`, `rtl/tahminci_2bit.v` | Dallanma tahmini | `dallanma_tahmini.py` |
| `test/tb_islemci.v` | Testbench | |
| `dogrula.py` | Python ile karşılaştırma | |
| `sentez.py` | FPGA için MHz ve alan ölçümü | |

## Çalıştırma

```
uv run python verilog/dogrula.py                                  # iverilog gerekir
uv run python verilog/dogrula.py --dalga hibrit -o dalga.vcd      # GTKWave ile açılır
uv run --with yowasp-yosys --with yowasp-nextpnr-ecp5 python verilog/sentez.py
```

## Doğrulama (25 Aralık)

- 25 doğrulama çağrısı × 2 program: 50/50 birebir aynı.
- 2.000 rastgele program, 4 yapılandırma (yönlendirme açık/kapalı × tahmin yok/2 bit): 2.000/2.000 aynı.

## Sentez (22 Aralık; Lattice ECP5-25F, hız sınıfı 6; 5 yerleştirmenin ortancası)

| Yapılandırma | MHz (aralık) | LUT | Flip-flop | Çarpıcı |
|---|---|---|---|---|
| Standart (yalnızca `mul`) | 45,1 (43,9–46,7) | 2198 | 615 | 3 |
| Dört çarpımlı (+ `dot4`) | 43,0 (42,1–43,9) | 2290 | 615 | 7 |
| Dört çarpımlı, tahmin yok | 42,6 (42,1–43,9) | 1689 | 413 | 7 |

Bu ölçümden sonra denenip bırakılan iki birim (`vdotm`, perceptron tahminci) koddan çıkarıldı; sentez yinelenmedi.

Hepsinde 40 blok RAM (80 KB bellek). Gerçek kartta denenmedi; MHz, araçların zamanlama hesabıdır.

`dot4` ayrı 4 çarpıcıyla kuruldu. Python tarafındaki "mevcut 32-bit çarpıcı 4 şeride bölünür"
varsayımı burada kullanılmadı.
