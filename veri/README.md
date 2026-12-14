# Test verisi ve olay kütüphanesi

Tüm veriler **elle yazılmış ve kurgusaldır**; gerçek kişi, telefon numarası ya da olay içermez (KVKK).

| Dosya | Ne için | Kim kullanır |
|---|---|---|
| `olay_kutuphanesi.json` | Olay türleri (risk + gereken birimler) ve her tür için örnek cümleler | AI-1 anlam araması, AI-2 eğitimi (BOM) |
| `riskli_kelimeler.json` | Riskli ifadeler ve ağırlıkları (0–100) | Kelime puanı, trie / hash (VY) |
| `test_cagrilari.json` | Beklenen sonucu bilinen test ve demo çağrıları | Doğruluk ölçümü, demo, yük testi tohumu |

## Kurallar
1. **Sızıntı yok:** Test çağrılarındaki cümleler olay kütüphanesinde bulunmaz. Aksi hâlde anlam araması "ezber" yapmış olur ve doğruluk ölçümü yanıltıcı çıkar.
2. **Seviye eşikleri:** KIRMIZI ≥ 75, TURUNCU 45–74, SARI < 45. Bir test çağrısının beklenen seviyesi, olay türünün risk değerinden gelir.
3. **Gruplar:** Aynı `grup` değerine sahip çağrılar aynı olayın tekrar çağrılarıdır ve tek kartta birleşmelidir (yer + zaman + anlam).
4. **Etiketler:** Her test çağrısı neyi sınadığını `etiketler` alanında belirtir (şive, panik, ses→metin hatası, çelişki, prompt injection...). Açıklamaları `test_cagrilari.json` içindedir.
5. **Konum:** Erzurum indirme kutusunun içinde olmalıdır (enlem 39,84–39,97; boylam 41,08–41,40).

## Örnek eklerken
- Olay kütüphanesine her türden **en az 3** cümle; farklı kelimelerle aynı anlam.
- Test çağrılarına özellikle zor durumlar: şiveli, kesik kesik, yazım hatalı, yabancı dil, hafife alınan kritik durumlar.
- 10 bin senaryoluk yük testi bu çağrılardan **türetilerek** (konum ve zaman değiştirilerek) üretilecektir.

## Mevcut durum
- Olay kütüphanesi (sürüm 1): 18 olay türü, 52 örnek
- Riskli ifadeler (sürüm 1): 48
- Test çağrıları (sürüm 2): **1000 çağrı**
  - 30'u elle yazılmış (`kaynak: elle`), 970'i elle yazılmış ifade kalıplarından türetilmiş (`kaynak: turetilmis`)
  - Seviye: 541 KIRMIZI, 189 TURUNCU, 270 SARI; 230 asılsız
  - 68 birleştirme grubu (180 çağrı, 2–4 çağrılık), 22 güncelleme (increase-key) çağrısı
  - 21 tekrar arayan numara (76 çağrı)
  - Zorluk etiketleri: 91 şive, 91 panik, 91 ses→metin hatası, 49 çelişki, 36 kütüphanede olmayan olay, 31 hafife alınan kritik durum, 21 yabancı dil, 16 prompt injection
  - Konumlar Erzurum yol ağındaki gerçek düğümlerden seçilmiştir
