# Test verisi ve olay kütüphanesi

Tüm veriler **kurgusaldır**: elle yazılmış ya da elle yazılmış ifade kalıplarından türetilmiştir; gerçek kişi, telefon numarası ya da olay içermez (KVKK).

| Dosya | Ne için | Kim kullanır |
|---|---|---|
| `olay_kutuphanesi.json` | Olay türleri (risk + gereken birimler) ve her tür için örnek cümleler | Boyut küçültme, eğitim, vektörün 8 bit ölçeği |
| `test_cagrilari.json` | Beklenen sonucu bilinen 1.000 çağrı | Eğitim, doğruluk ölçümü, yük testi |
| `siniflar.json` | 18 türün sırası, kodu, adı, riski ve birimleri | Eğitim, servis, simülatör |
| `uretilen/` | Eğitilmiş model (`siniflandirici.npz`), dönüşüm (`pca.npz`) ve bilgileri | Servis, simülatör |
| `onbellek/ham_vektorler.npz` | 52 örnek ve 1.000 çağrının bge-m3 vektörleri; metin içermez | Testler ve ölçümler |

## Kurallar
1. **Sızıntı yok:** Test çağrılarındaki cümleler olay kütüphanesinde bulunmaz. Aksi hâlde anlam araması "ezber" yapmış olur ve doğruluk ölçümü yanıltıcı çıkar.
2. **Seviye eşikleri:** KIRMIZI ≥ 75, TURUNCU 45–74, SARI < 45. Bir test çağrısının beklenen seviyesi, olay türünün risk değerinden gelir.
3. **Gruplar:** Aynı `grup` değerine sahip çağrılar aynı olayın tekrar çağrılarıdır ve tek kartta birleşmelidir (yer + zaman + anlam).
4. **Etiketler:** Her test çağrısı neyi sınadığını `etiketler` alanında belirtir (şive, panik, ses→metin hatası, çelişki, prompt injection...). Açıklamaları `test_cagrilari.json` içindedir.
5. **Konum:** Erzurum indirme kutusunun içinde olmalıdır (enlem 39,84–39,97; boylam 41,08–41,40).
6. **Bölümler (`bolum`):** Her test çağrısı tek bir bölüme aittir:
   - `egitim`: Boyut küçültme (PCA) ve sınıflandırıcı bunlardan öğrenir.
   - `dogrulama`: Eşik ve ağırlık ayarı bunlarla yapılır.
   - `test`: Raporlanacak başarı oranı; **en sonda bir kez** açılır, ayar için kullanılmaz.
   Elle yazılan 30 çağrı her zaman `test`'tedir. Aynı gruptaki ve aynı numaradan gelen çağrılar aynı bölümde tutulur (bilgi sızmasın diye).
   Canlı sistemde gelen yeni çağrılar hiçbir bölüme girmez; sistem çalışırken öğrenmez.

## Örnek eklerken
- Olay kütüphanesine her türden **en az 2** cümle; farklı kelimelerle aynı anlam.
- Test çağrılarına özellikle zor durumlar: şiveli, kesik kesik, yazım hatalı, yabancı dil, hafife alınan kritik durumlar.
- Yük testinin 10.000 çağrısı, 200 doğrulama çağrısından yinelenerek seçilir (`tests/yuk_testi.py`).

## Mevcut durum
- Olay kütüphanesi (sürüm 1): 18 olay türü, 52 örnek
- Test çağrıları (sürüm 3): **1000 çağrı**
  - Bölümler: 601 eğitim, 200 doğrulama, 199 test (olay türü, seviye ve asılsız oranı her bölümde dengeli)
  - 30'u elle yazılmış (`kaynak: elle`), 970'i elle yazılmış ifade kalıplarından türetilmiş (`kaynak: turetilmis`)
  - Seviye: 541 KIRMIZI, 189 TURUNCU, 270 SARI; 230 acil olmayan (olay türü `acil_degil`; VY için `beklenen.asilsiz` alanı ayrıca tutulur)
  - 68 birleştirme grubu (180 çağrı, 2–4 çağrılık), 22 güncelleme (increase-key) çağrısı
  - 21 tekrar arayan numara (76 çağrı)
  - Zorluk etiketleri: 91 şive, 91 panik, 91 ses→metin hatası, 49 çelişki, 36 kütüphanede olmayan olay, 31 hafife alınan kritik durum, 21 yabancı dil, 16 prompt injection
  - Konumlar Erzurum yol ağındaki gerçek düğümlerden seçilmiştir
