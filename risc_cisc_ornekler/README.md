# RISC / CISC örnekleri

Aynı 6 program iki mimaride: `risc/` RISC-V (RARS ile çalışır), `cisc/` x86 32-bit (SASM ile çalışır).
Amaç: iki yaklaşımın farkını aynı iş üzerinde görmek.

| # | Program | Beklenen çıktı | RISC-V komut | x86 komut | Farkın sebebi |
|---|---|---|---|---|---|
| 01 | Toplama | 150 | 5 (`la` açılınca 6) | 2 | x86 `add` belleğe doğrudan yazar; RISC-V'de önce `lw`, sonra `sw` |
| 02 | Dizi elemanı | 80 | 5 (6) | 2 | x86 `[taban + i*4]` adresleme modu; RISC-V'de `slli` + `add` + `lw` |
| 03 | Dizi toplamı | 225 | 7 / tur | 5 / tur | x86 `add eax, [dizi + esi*4]` okuma + toplama tek komut |
| 04 | if / else | 2 | 6 (7) | 5 | RISC-V dallanma karşılaştırmayı kendi yapar; x86'da `cmp` + `jl` |
| 05 | Fonksiyon | 49 | 3 | 3 | Sayı aynı; dönüş adresi RISC-V'de register'da (`ra`), x86'da stack'te |
| 06 | Nokta çarpım | 100 | 9 / eleman | 7 / eleman | x86 `imul` bellekten okuyup çarpar; planlanan RMAC ile 4 eleman 1 komut |

Komut sayıları yazdırma ve çıkış komutları hariç, kaynak koddaki komutlardır.

**Okurken akılda tutulacak:** x86 daha az komut çalıştırıyor, ama bellekle işlem yapan komutları
birkaç çevrim sürüyor (CPI yüksek). RISC-V daha çok komut çalıştırıyor, ama her biri basit ve
pipeline'a uygun (CPI ≈ 1). Hangisinin daha hızlı olduğunu tek başına komut sayısı söylemez:

CPU süresi = Komut sayısı × CPI × Çevrim süresi

## Çalıştırma

- **RISC-V:** RARS → File → Open → `risc/xx.asm` → F3 (assemble) → F5 (çalıştır)
- **x86:** SASM → File → Open → `cisc/xx.asm` → Build → Run. Dosyalar SASM'in `io.inc`
  makrolarını (`PRINT_DEC`) ve `CMAIN` giriş noktasını kullanıyor; SASM'de x86 (32-bit) modunu seç.
