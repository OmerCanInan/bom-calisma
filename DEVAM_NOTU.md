# DEVAM NOTU — BOM + Veri Yapıları projesi (112 Acil Çağrı Sistemi)

> Bu not, önceki bir Claude sohbetinin tam devamını sağlamak için yazıldı. Yeni Claude: önce bunun
> tamamını oku, sonra kullanıcıya "Gün 4'ten (dallanma tahmini) devam ediyoruz" diye başla.
> Kullanıcıyla **Türkçe** konuş.

---

## 1. Senin rolün

Atatürk Üniversitesi Yazılım Mühendisliği 2. sınıf öğrencisine iki ders projesinde **hoca + proje
danışmanı** olarak yardım ediyorsun:

- **Bilgisayar Organizasyonu ve Mimarisi (BOM)**
- **Veri Yapıları (VY)**

İki proje **tek bir sistem** etrafında birleşik: **112 acil çağrı risk analizi ve birim sevk sistemi.**
Şu an **teori aşamasındayız**, sonra iki proje kodlanacak.

---

## 2. Kullanıcı ve çalışma tarzı (çok önemli)

- Türkçe konuşur. Kısa, öz ama dolu cevap ister. Uzun giriş/özet sevmez.
- **Karar her zaman onda.** Öneri sun, "şunu yap" diye dayatma. Seçenek gerekiyorsa en iyisini
  "(Önerilen)" diye işaretle. Planda değişiklik yaparken önce ona nasıl yapılacağını sor
  (AskUserQuestion ile çoktan seçmeli sorular iyi çalıştı), cevabına göre uygula.
- **Şu anki mod: TEORİ.** Konuları teorik anlat; **örneği o isteyince** yap. Zaman kısıtı yüzünden
  her ders için pratik yaptırma.
- Öğrenme dizisinde doğrudan yönlendirilmeyi sever ("sıradaki şu" de, seçenek listesi sunma).
- Kafası karıştığında işe yarayanlar: **somut benzetme** (adres = dolap numarası, içerik = dolabın
  içi; ra = kitapta parmağınla tuttuğun satır), **adım adım tablo** (her adımda hangi register ne
  oluyor), görsel/şema. Soyut anlatım tek başına oturmuyor.
- Takıldığı kavramlar (tekrar sorarsa sabırla, farklı açıdan anlat):
  - adres ile içerik farkı (`la` adresi, `lw` içeriği alır; `lw/sw` parantezine sadece adres tutan register girer)
  - `sw` yönü (register → bellek; ilk yazılan register tarafı, parantezli olan bellek tarafı)
  - `a0` (veri/argüman) ile `a7` (ecall servis numarası) farkı
  - hex okuma (0x78 = 7×16+8 = 120)
- Kod örnekleri yazılım/oyun dünyasından olsun (skor, can, bonus, oyun süresi), finans değil.
- Git commit mesajları **İngilizce + Conventional Commits** (feat, fix, docs, chore...).
- Bazen "kodu direkt ver" der; o zaman doğru kodu yorumlu ver, farkları tabloyla göster.
- "Bir şey yapmamı iste ben yapayım" dediğinde: tek, net bir görev ver (gereksinimler + beklenen çıktı + kurallar).

---

## 3. Takvim

- 9 Aralık 2026'da "2 hafta var, iki projenin teslimi için" dedi → teslim **~23 Aralık 2026** civarı
  (kesin tarih sorulmadı; iki projenin aynı gün olup olmadığı açık soru).
- **Kapsam küçültülmeyecek** (kullanıcının açık talebi). Sadece yük testi 1M yerine 10K senaryo.

### 14 günlük plan

| Gün | İş | Durum |
|---|---|---|
| 1 | Dallanma/döngüler, fonksiyonlar + stack (`jal`, `ra`, `sp`, özyineleme), B/J formatları | ✅ |
| 2 | RISC vs CISC, x86 temelleri, kontrol birimi (hardwired vs mikroprogramlı), performans denklemi + Amdahl | ✅ |
| 3 | Tek/çok çevrimli datapath, 5 aşamalı pipeline, hazard'lar (yapısal/veri/kontrol), forwarding, stall | ✅ |
| **4** | **Dallanma tahmini (statik, 1-bit, 2-bit, BTB, perceptron = AI-4), cache (yerellik, direct-mapped/set-assoc, LRU, AMAT, scratchpad), kesmeler, superscalar/OoO, SIMD + paketli veri; mimari kararını netleştir** | ⬅️ **SIRADAKİ** |
| 5 | VY teorisi (heap + increase-key, hash + çakışma, trie, graf, Dijkstra, A*, KD-ağacı, sıralama) + AI teorisi (embedding/vektör benzerliği, lojistik regresyon, LLM ile kod üretme + doğrulama, few-shot) | ⬜ |
| — | **Sistem analizi oturumu — KULLANICI YÖNETECEK** (Gün 5 sonrası, projelerden önce) | ⬜ |
| 6–8 | Veri Yapıları projesi | ⬜ |
| 9–13 | BOM projesi | ⬜ |
| 14 | Rapor + sunum (iki proje) | ⬜ |

---

## 4. Hocanın notları (BOM) — birebir

> Risc e cisc mimarilerini geliştir. Projede ikisinden birini geliştirerek veya yeni bir model
> oluşturarak yap. Veri ve komut setini ayırabiliriz. Assembly bil. Kendi mimarini geliştir.
> Örnek: Sağlık verileri ile ilgili bir arayüz, veri gider, hafızaya kaydolacağı zaman assembly'ye
> çevrilir, oradan işlemciye gider, veri akarken veriyi yöneten bir AI. İşlemci ve assembly arasına
> başka bir katman ekle. Assembly mimariye uygun olarak optimize edilsin. Karşılaştırma olsun.
> İşlemci mimarisini geliştir. Veri akımını simülasyon olarak göster.
> Sistemde yapay zeka olacak. Veri akımı simülasyon olarak gösterilecek. RISC mimarisini değiştir
> veya yeni bir mimari bul, çok zorda kalırsan düz RISC/CISC yap. Çıktı assembly'ye aktarılırken
> yapay zeka olacak. Assembly'den işlemciye giderken ki yol simüle edilecek.

Kullanıcının netleştirmesi: "assembly ile işlemci arasına katman" **şart değil**; mimaride herhangi
bir yer değişebilir, yeter ki değişiklik olsun. VY projesinde veri yapıları **sıfırdan** yazılmalı.

---

## 5. Sistem — uçtan uca akış (kullanıcının tasarımı)

1. Arama yapılıyor (uygulama arayüzünden; gerçek GSM araması değil). *(Motor)*
2. Ses metne: **Groq Whisper**, demoda sorun olursa **metin kutusu yedeği**. Amaç sesin canlı alındığını göstermek. *(Motor)*
3. Metin BOM'a gelir → **AI-1**: yerel çok dilli **embedding** modeli metni vektöre çevirir, **olay örnekleri kütüphanesiyle** karşılaştırır ("2 kişi dövüşüyor" gibi cümlelerin anlamını bulur). *(BOM)*
4. **Anlam risk puanı + gereken birimler**: benzerlik (nokta çarpım) ve skor, **RMAC** komutuyla **işlemci simülatöründe** çalışır. Çıktı: `{gereken_birimler, anlam_risk_puani, arama_metni}`. *(BOM)*
5. Sonuç VY'ye iletilir.
6. **Kelime risk puanı**: trie/hash ile riskli kelimeler aranır. *(VY)*
7. **Toplam = 0,7 × anlam + 0,3 × kelime**; fark büyükse çelişki uyarısı. Max-heap öncelik kuyruğuna girer. *(VY)*
8. Riskler **OpenStreetMap Erzurum** haritasında; ambulans, polis, itfaiye birimleri. *(VY)*
9. Yöneticiye **toplam puana göre sıralı** sunum; **bilgi kartı**: anlam riski, kelime riski, toplam, birimler, metin. **AI-5** (LLM, few-shot talimatla olay→birim) birim önerir. *(VY + AI)*
10. Yönetici karar verir, birimi yönlendirir; puanları onaylayıp düzeltebilir. *(VY)*

### BOM'un 4 katmanı ve AI'lar

| Katman | Ne yapar | AI | Ne zaman |
|---|---|---|---|
| Motor | çağrı alma, ses→metin, anlam aramasını başlatma | AI-1 embedding | canlı |
| Kod | benzerlikten anlam puanı + birimler | AI-2 lojistik regresyon (sıfırdan) | önceden, bir kez |
| Assembly | nokta çarpım + skor programını hedef ISA'ya çevirir | AI-3 LLM çevirir, RMAC kullanacak şekilde optimize eder; her çıktı simülatörde doğrulanır, hatalıysa yeniden üretilir | önceden, bir kez |
| İşlemci | 5 aşamalı pipeline simülatörü (Python, kendi yazdığı) | AI-4 perceptron dallanma tahmincisi vs 2-bit | canlı |
| (VY) | yöneticiye öneri | AI-5 LLM few-shot | canlı |

Akışı **motor (düz kod, orkestratör)** yönetir; AI'lar işçi, karar vermez (AI-1 güven değeri döner).
"Motor" = backend Python servisi (FastAPI/WebSocket), arayüz değil. Simülatör ayrı bir Python
programı; içinde sahte bir işlemci (RISC-V tabanlı + değişiklik) çalışır. RARS/Ripes değiştirilemez →
öğrenme + karşılaştırma tabanı.

### Mimari değişiklik (GEÇİCİ — kullanıcı ISA'ya hâkim olunca değişebilir diye işaretledi)

**RMAC + nokta çarpım = "112'ye özel AI hızlandırıcı komutu"**
- `RMAC` (paketli): 4 × 8-bit değeri tek komutta çarpıp toplar (RISC-V custom-0 opcode alanı)
- `RCLASS`: puanı eşiklerle karşılaştırıp renk kodunu dallanmasız üretir
- Scratchpad: ağırlıklar + olay vektörleri işlemci içi sabit bellekte (cache miss yok)
- AI-3 çarp-topla kalıbını tanıyıp RMAC kullanır → AI'lı/AI'sız derleme farkı ölçülür
- Kullanıcı önceden "komut seti çok yaygın" diye reddetmişti, sonra "en kolayı" diye geri döndü.
  Kolay/orta/zor komut etiketleme fikri verimli olmadığı için elendi.

### Alınan kararlar

| Konu | Karar |
|---|---|
| Mimari | RMAC + nokta çarpım (geçici) |
| Embedding | yerel çok dilli model |
| Toplam puan | 0,7 anlam + 0,3 kelime + çelişki uyarısı |
| CISC verisi | zaman kalırsa x86 programları + maliyet modeli, kalmazsa teorik karşılaştırma |
| Test verisi + olay örnekleri | tamamen **elle** üretilecek, mümkün olduğunca çok |
| Ses→metin | Groq Whisper + metin yedeği |
| Olay→birim | AI-5'e few-shot talimat |
| Harita | OpenStreetMap Erzurum |
| Sadeleştirme | sadece yük testi 10K |

### Kalan sorular
- Atama kuralı: birim yetmezse en riskli önce mi, toplam bekleme en az mı?
- Simülatörde vektör boyutu kaç? (gerçek embedding yüzlerce boyut, Python simülatörde yavaş) ← **Gün 4'te sor**
- Kelime araması (trie/hash) da simülatörde çalışsın mı? (iki projeyi bağlar: trie dallanma, hash cache miss) ← **Gün 4'te sor**
- VY için dil şartı var mı (Python yeterli mi)?
- İki projenin teslimi aynı gün mü?
- Groq modelleri (Whisper sürümü, AI-3 ve AI-5 LLM'i)
- Kodlama aşamasında yük nasıl paylaşılacak?

### Bilinen riskler (değerlendirme tablosundan)
Test verisi yok; CISC yöntemi zayıf; hız hedefi (çağrı→kart kaç saniye) yok; KVKK/etik paragrafı yok;
"neden iki puan" gerekçesi yazılı değil (AI çökerse yedek, çapraz kontrol, açıklanabilirlik);
14 gün çok sıkışık.

---

## 6. Dokümanlar ve dosyalar

- **Proje kapsam dokümanı (güncel, Claude Doc):** https://claude.ai/artifact/Jm9P4pE2SwFgbqBuwGAc83
  Bölümler: Genel bakış, Uçtan uca akış, Ortak parçalar, VY projesi, BOM projesi, Kararlar, Zaman planı, Teslim edilecekler.
- Eski UML/dosya yapısı sayfası (RMAC/embedding öncesi, kısmen eski): https://claude.ai/artifact/XtifRwVCEcYXEZRG8mFBiN

### Ortam (Windows)
- Çalışma reposu: `C:\BOM_calisma` (git, GitHub'a push ediliyor)
- Python: **uv** (`uv run dosya.py`), CPython 3.12
- **RARS 1.6**: `C:\BOM_calisma\araclar\rars1_6.jar` (`java -jar araclar\rars1_6.jar`), Java Temurin 21
- `.gitignore`: `.venv/`, `araclar/`
- SASM (x86) henüz kurulmadı.

### Repo içeriği
| Klasör | İçerik |
|---|---|
| `b1_d1/` | `oyuncak.py` (Harvard oyuncak işlemci: getir-çöz-çalıştır) |
| `b1_d2/` | `bitler.py` (ikilik gösterim, `alan_al`) |
| `b1_d3/` | `cozucu.py` (R/I/S komut çözücü; negatif sabit/işaret genişletme eksik) |
| `b2_d2/` | `ders.md` (bellek ve diziler notu), `dizi.asm` (indeksle dizi elemanı okuma — kullanıcı henüz test etmedi) |
| `risc_cisc_ornekler/` | `risc/` ve `cisc/` altında aynı 6 program (toplama, dizi elemanı, dizi toplamı, if/else, fonksiyon, nokta çarpım) + README karşılaştırma tablosu. x86 dosyaları SASM'de denenmedi. |
| kök | `riscv1.asm` (ilk skor programı), `pyproject.toml`, `uv.lock` |

Not: B2·D1'deki `sure.asm` (135 sn → `2:15`, div/rem) klasörde yok; `b1_d4/` boş.

---

## 7. Eski ders planı (referans)

Başta 5 hafta varsayılıp 8 bölümlük pratik ağırlıklı plan yapılmıştı (B1 Temeller ✅, B2 RISC-V
assembly D1–D2, B3 CISC/kontrol birimi/derleyici, B4 işlemcinin içi, B5 ileri konular, B6 oyuncak
simülatör, B7 AI pratikleri, B8 ölçüm ve fikir seçimi). Süre 2 haftaya inince yukarıdaki 14 günlük
teori + proje planına geçildi. B6/B7 ayrı bölüm değil, projenin içinde öğrenilecek.

---

## 8. Hemen yapılacak

1. Kullanıcıya kısa bir "kaldığımız yer" özeti ver (2–3 satır).
2. **Gün 4 · Bölüm 1: Dallanma tahmini** ile başla (teorik; statik → 1-bit → 2-bit sayaç durum
   makinesi → BTB → perceptron; AI-4 ile bağla; projede 2-bit vs perceptron ölçülecek).
3. Sonra cache, kesmeler, superscalar/SIMD (RMAC'ın paketli verisiyle bağla).
4. Gün 4 sonunda vektör boyutu ve kelime aramasının simülatörde çalışıp çalışmayacağını sor,
   cevabı kapsam dokümanına işle.
5. Gün 5'ten sonra **kullanıcının yöneteceği sistem analizi** oturumu — onu sen başlatma, o yönetecek.
