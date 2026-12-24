# Verilog işlemci

`src/bom_calisma/simulator/` içindeki 5 aşamalı işlemcinin donanım tarifi. Python simülatörü hakemdir:
aynı programda yazmaçlar, bellek ve çevrim sayıları birebir aynı çıkmak zorundadır.

| Dosya | Ne | Python karşılığı |
|---|---|---|
| `rtl/islemci.v` | Boru hattı, yönlendirme, bekleme, boşaltma | `boru_hatti.py` |
| `rtl/cozucu.v` | Kontrol birimi + sabit sayı üreteci | `KONTROL`, `cozumle` |
| `rtl/alu.v`, `rtl/dot4.v`, `rtl/dallanma_kosulu.v` | Hesaplama | `ALU`, `dot4`, `KOSUL` |
| `rtl/vdotm.v` | CISC komutunun durum makinesi | `vdotm_hesapla`, `vdotm_maliyet` |
| `rtl/yazmac_dosyasi.v` | 32 yazmaç | `x` |
| `rtl/komut_bellegi.v`, `rtl/veri_bellegi.v` | Harvard bellek (blok RAM) | `bellek.py` |
| `rtl/hedef_tamponu.v`, `rtl/tahminci_*.v` | Dallanma tahmini | `dallanma_tahmini.py` |
| `test/tb_islemci.v` | Testbench | |
| `dogrula.py` | Python ile karşılaştırma | |
| `sentez.py` | FPGA için MHz ve alan ölçümü | |

## Çalıştırma

```
uv run python verilog/dogrula.py                                  # iverilog gerekir
uv run python verilog/dogrula.py --dalga hibrit -o dalga.vcd      # GTKWave ile açılır
uv run --with yowasp-yosys --with yowasp-nextpnr-ecp5 python verilog/sentez.py
```

## Doğrulama (22 Aralık)

- 25 doğrulama çağrısı × 4 program: 100/100 birebir aynı.
- 3000 rastgele program, 12 yapılandırma (yönlendirme açık/kapalı × 3 tahminci × 2 vdotm kipi): 3000/3000 aynı.

## Sentez (Lattice ECP5-25F, hız sınıfı 6; 5 yerleştirmenin ortancası)

| Yapılandırma | MHz (aralık) | LUT | Flip-flop | Çarpıcı |
|---|---|---|---|---|
| RISC (yalnızca `mul`) | 45,1 (43,9–46,7) | 2198 | 615 | 3 |
| Hibrit (+ `dot4`) | 43,0 (42,1–43,9) | 2290 | 615 | 7 |
| CISC (+ `vdotm`) | 42,8 (41,4–43,4) | 2478 | 757 | 4 |
| Hibrit, tahmin yok | 42,6 (42,1–43,9) | 1689 | 413 | 7 |

Hepsinde 40 blok RAM (80 KB bellek). Gerçek kartta denenmedi; MHz, araçların zamanlama hesabıdır.

`dot4` ayrı 4 çarpıcıyla kuruldu. Python tarafındaki "mevcut 32-bit çarpıcı 4 şeride bölünür"
varsayımı burada kullanılmadı.
