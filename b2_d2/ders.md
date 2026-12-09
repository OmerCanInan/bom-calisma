# B2 · Ders 2 — Bellek ve Diziler

## 1. Dizi bellekte nasıl durur?

```asm
.data
skorlar: .word 50, 20, 80, 10, 65
```

Elemanlar art arda dizilir, her biri 4 byte yer kaplar:

| adres        | indeks | değer |
|--------------|--------|-------|
| 0x10010000   | 0      | 50  ← `skorlar` (dizinin başı) |
| 0x10010004   | 1      | 20    |
| 0x10010008   | 2      | 80    |
| 0x1001000c   | 3      | 10    |
| 0x10010010   | 4      | 65    |

**Temel formül:**

```
eleman_adresi = başlangıç + indeks × 4
```

Python'da `skorlar[i]` yazınca bu hesabı dil yapar; assembly'de sen yaparsın.

## 2. i'nci elemanı okumak — 4 adım

```asm
    la   t0, skorlar       # t0 <- dizinin başlangıç ADRESİ
    li   t1, 2             # t1 <- indeks (i = 2)
    slli t2, t1, 2         # t2 <- i × 4   (2 bit sola kaydırma = ×4)
    add  t2, t0, t2        # t2 <- başlangıç + i×4 = elemanın adresi
    lw   t3, 0(t2)         # t3 <- skorlar[2] = 80
```

- **Neden `mul` değil `slli`?** 4 = 2², kaydırma çarpmadan ucuz.
- **Neden `lw t3, 8(t0)` değil?** Komuttaki ofset **sabit** olmak zorunda. İndeks çalışma
  anında değişiyorsa (döngü, kullanıcı girdisi), adresi çalışma anında hesaplarsın.

## 3. Hizalama

`lw` / `sw` adresi **4'ün katı** olmalı. B1'deki 105 adresi hatası kısmen buydu
(105, 4'e bölünmez).

## 4. Byte erişimi ve metinler

```asm
.data
isim: .asciz "Kaan"      # bellekte: 'K' 'a' 'a' 'n' 0
```

- `.asciz` sonuna **0** ekler → "metin bitti" işareti.
- Karakter = 1 byte → indeks × 1, kaydırma gerekmez.

| Komut       | Boyut         | Not                          |
|-------------|---------------|------------------------------|
| `lw` / `sw` | 4 byte (word) | adres 4'ün katı olmalı       |
| `lh` / `sh` | 2 byte (half) | adres 2'nin katı olmalı      |
| `lb` / `sb` | 1 byte        | hizalama şartı yok           |
| `lbu`       | 1 byte        | işaretsiz okur (sola 0 doldurur) |

`lb` ile `lbu` farkı = B1·D2'deki işaret genişletme.

## 5. Little-endian

Bir word belleğe yazılırken **en düşük byte en küçük adrese** konur.
`0x12345678` bellekte:

```
adres:  +0   +1   +2   +3
byte :  78   56   34   12
```

RARS ve x86 little-endian'dır. Data Segment'te byte byte bakınca sıranın "ters"
görünmesinin sebebi bu.

---

## Görev — skor tablosundan istenen oyuncuyu göster

```asm
.data
skorlar: .word 50, 20, 80, 10, 65
```

- Kullanıcıdan bir **indeks** al (0–4): `a7 = 5`, `ecall` → sayı **a0'a** gelir.
- O indeksteki skoru ekrana yazdır (`a7 = 1`).
- Programı bitir (`a7 = 10`).

**Örnek:** 2 girilirse `80`, 4 girilirse `65`.

Dosya: `b2_d2/dizi.asm`

## Kendini sına

1. `skorlar` dizisinin 3. indeksinin adresi ne? (Başlangıç `0x10010000`)
2. Kullanıcı 7 girerse ne olur? Neden?
3. `.asciz "Kaan"` bellekte kaç byte yer kaplar?
