# Dallanma, döngüler, fonksiyonlar ve stack — örnekler

Gün 1 teorisinin RISC-V örnekleri. Hepsi RARS ile çalışır: File → Open → F3 (assemble) → F5 (çalıştır),
adım adım izlemek için F7.

## dallanma/

| Dosya | Konu | Çıktı | RARS'ta neye bak |
|---|---|---|---|
| `01_if_else.asm` | if / else if / else | 81 → 2, 60 → 1, 30 → 0 | Hangi `bge`'de pc'nin atladığı |
| `02_while.asm` | while: kontrol başta | 7 | Her turda t0'ın 15 azalması |
| `03_for_indeks.asm` | for: indeks ile, 7 komut/tur | 225 | t1 (i) ve t4 (adres) |
| `04_for_adres.asm` | for: adres ilerleterek, 5 komut/tur | 225 | t0'ın 4'er artması |
| `05_en_buyuk.asm` | döngü + if birlikte | 80 | t1'in sadece daha büyük değer gelince değişmesi |

**Kurallar:** Assembly'de koşulun **tersi** yazılır (koşul tutmuyorsa bloğun üstünden atla).
`if` bloğunun sonundaki `j` unutulursa program `else` bloğuna düşer. Döngü = başlangıç, kontrol,
gövde, artırma + geri dönüş.

## fonksiyon_stack/

| Dosya | Konu | Çıktı | RARS'ta neye bak |
|---|---|---|---|
| `01_kare.asm` | yaprak fonksiyon, `jal` / `ret` | 49 | `ra` (x1) `jal`'dan sonra ne oluyor |
| `02_ic_ice_cagri.asm` | iç içe çağrı, ra'yı stack'e kaydetme | 27 | `sp` (x2) ve stack bölgesindeki değerler |
| `03_faktoriyel.asm` | özyineleme | 5 → 120 | Her çağrıda sp'nin 8 azalması |

**Kurallar:** `jal ra, f` → ra = dönüş adresi, `ret` → pc = ra. Başka fonksiyon çağıran fonksiyon
ra'yı stack'e kaydeder. Çağrıdan sonra hâlâ lazım olan değer `t` register'ında tutulmaz
(çağrılan bozabilir): ya stack'e ya `s` register'ına konur.
