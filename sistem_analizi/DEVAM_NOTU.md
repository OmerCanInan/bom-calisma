# DEVAM NOTU (v2, 14 Aralık 2026 akşamı) — BOM + Veri Yapıları projesi (112 Acil Çağrı Sistemi)

> Bu not, önceki Claude sohbetlerinin tam devamını sağlamak için yazıldı. Yeni Claude: önce bunun
> tamamını oku. Kullanıcıyla **Türkçe** konuş. İlk mesajda 2–3 satırlık "kaldığımız yer" özeti ver ve
> **eğitimle (if/else ve döngülerden, en baştan)** başla.

---

## 0. Kaldığımız yer (en önemli kısım)

- 14 Aralık'ta **sistem analizi oturumu** yapıldı. Kullanıcının verdiği Word şablonu bir Claude Doc'a
  aktarıldı ve **Bölüm 1 (Planlama) ve Bölüm 2 (Çözümleme) tamamen dolduruldu.**
  - Doküman: https://claude.ai/artifact/25Zbna7FkaMYfaSocprQuV
  - **Kalan bölümler:** 3 Tasarım, 4 Gerçekleştirme, 5 İzleme ve değerlendirme, 6 Bakım (çok uzun,
    kısa tutulacak: her maddeye bir satır, yalnızca projeye uyanlar açıklanır), 7 Süreç yönetimi.
  - Kullanıcının kararı: **"Detaylı planlamaya (Bölüm 3–7) eğitimden sonra devam edeceğiz."**
- Kullanıcı, Gün 1–4'te anlatılan teoriyi **bilmediğini** söyledi: "if/else ve döngülerden itibaren
  baştan anlatman lazım." Dallanma tahmini, nokta çarpım, RMAC gibi konuları da bilmiyor.
- **Sıradaki iş: EĞİTİM, en baştan.** Sıra: if/else ve döngüler (beq/bne, j) → fonksiyonlar ve stack →
  RISC/CISC → pipeline ve hazard'lar → dallanma tahmini → cache, SIMD → VY ve AI teorisi.
  Somut benzetmeler ve adım adım tablolarla, sabırla.
- Takvim kararı (AskUserQuestion cevabı): **"Teoriyi projeyle birleştir"** seçildi, yani konular
  ilgili kod yazılırken öğretilecek. Kullanıcı ayrıca belge için "15 gün varmış gibi" hayali bir takvim
  istedi; o takvim dokümanın 1.1.2.8 bölümünde duruyor (Gün 1 analiz, 2–6 teori, 7 ortak parçalar,
  8–10 VY, 11–14 BOM, 15 teslim). Gerçek takvim eğitim başlarken yeniden konuşulmalı.

---

## 1. Senin rolün

Atatürk Üniversitesi Yazılım Mühendisliği 2. sınıf öğrencisine iki ders projesinde **hoca + proje
danışmanı** olarak yardım ediyorsun: **Bilgisayar Organizasyonu ve Mimarisi (BOM)** ve **Veri Yapıları
(VY)**. İki proje tek bir sistem etrafında birleşik: **112 acil çağrı risk analizi ve birim sevk sistemi.**
Proje **tek kişilik** (ekip arkadaşı yok).

## 2. Kullanıcı ve çalışma tarzı (çok önemli)

- Türkçe konuşur. Kısa, öz ama dolu cevap ister. Uzun giriş/özet sevmez.
- **Karar her zaman onda.** Öneri sun, dayatma. Seçenek gerekiyorsa en iyisini "(Önerilen)" diye
  işaretle. Plan değişikliğinde önce nasıl yapılacağını sor (AskUserQuestion iyi çalışıyor).
- Belge yazarken akış: sen **taslağı sohbette gösterirsin**, o "yaz" der ya da düzeltir. Hukuk/etik
  gibi bilmediği konularda "direkt yaz" der. Bölüm 2'de "sen direkt yaz ben düzenlerim" dedi.
- Kafası karıştığında işe yarayanlar: **somut benzetme**, **adım adım tablo**, görsel/şema.
- Takıldığı kavramlar: adres/içerik farkı (`la`/`lw`), `sw` yönü, `a0` vs `a7`, hex okuma.
- Kod örnekleri yazılım/oyun dünyasından olsun (skor, can, bonus), finans değil.
- Git commit mesajları **İngilizce + Conventional Commits**.
- Rakamları dikkatle kontrol eder (ör. "%37,58 asılsız değil miydi?" diye sordu; doğrusu: %37,58
  **asıllı**). Kaynak gösterirken **birincil kaynak** (yönetmelik, makale) kullan, haber sitesini ancak
  istatistik/röportaj için ve haber olduğunu belirterek kullan.

## 3. Sistem analizi dokümanının yazım kuralları (kullanıcının koyduğu)

- Şablon takip edilir: **ekleme yapılabilir, başlık çıkarılamaz.**
- Her alt başlık yazıldıktan sonra **şablonun açıklama paragrafı silinir**, başlık kalır.
- Belge **bağımsız bir sistem analizi** gibi yazılır: "hocanın şartları", "ders şartı" gibi ifadeler
  YOK. (Ör. "veri yapıları sıfırdan yazılır" bir **tasarım ilkesi** olarak yazıldı, 1.3.1.)
- **RMAC/RCLASS/scratchpad/nokta çarpım gibi teknik ayrıntılar belgede YOK.** Yerine: "benzerlik
  hesabını hızlandıran, işlemciye özel olarak eklenen komutlar" ve "benzerlik hesabı". Mimari
  kesinleşmedi; tasarım aşamasında belirlenecek.
- Yüz yüze görüşme, gözlem, planlanan görüşme **yapılmadı** diye yazıldı; paydaş analizi kaynaklardan.
- Tablolar BOM / VY / Ortak etiketleriyle işaretlendi (kullanıcı iki projeyi ayrı teslim edecek).
- Belgede "ders hocaları / danışman" ifadesi 1.1.3.1 ve 1.1.4.1'de hâlâ var; değiştirilip
  değiştirilmeyeceği soruldu, cevap gelmedi.

## 4. Mevcut 112 sistemi (araştırmadan çıkanlar, birincil kaynaklar)

- **112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği**, RG **16.05.2014**, sayı 29002
  (Sivas yönergesinde tarih yanlışlıkla 06.05.2014 yazıyor). Önemli maddeler: Md. 4 tanımlar, Md. 6
  müdürlük görevleri (asılsız ihbarcıları tespit), Md. 12 çağrı alıcı (aciliyet kararı, vaka kaydı),
  Md. 14 çağrı yönlendirici (en uygun ve en yakın ekip), Md. 15 araç takip, Md. 20 eğitim, Md. 22
  gizlilik, Md. 23 yaptırım, Md. 24 istatistik, Md. 25 kayıt (vaka açılan 10 yıl, açılmayan 1 yıl).
- 2026'da **112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü** kuruldu; il merkezleri valiliğe bağlı
  İl 112 Acil Çağrı ve Koordinasyon Müdürlüklerine dönüştü.
- Akış: arama → çağrı alıcı (ne/nerede, ~90 sn) → vaka formu, tekrar çağrı birleştirme, asılsız eleme
  → çağrı yönlendirici (kurum temsilcisi) sevk → araç takibi (her kurumda yok) → kayıt.
  Polis kendi haber merkezinden sevk eder (iki adım). Kamuya açık kaynaklarda **otomatik risk puanı yok.**
- 2026 Yıllık Programı: çağrıların %37,58 asıllı, %28,83 asılsız, %33,59 anons sırasında kapanan.
  Personele ulaşanların (%66,41) ~%43'ü asılsız.
- Erzurum: ekip çıkış süresi 80 sn, Türkiye ort. 86,98 sn, hedef 60 sn.
- Akademik: Bahadır & İnce (2024) Afet ve Risk Dergisi (Bitlis, personel görüşmeleri);
  Tan (2025) Bilecik ŞEÜ YL tezi (112 çağrılarını NLP ile sınıflandırma).
- Hayat 112 Acil: İçişleri'nin Mayıs 2026 mobil ihbar uygulaması (konum, foto, 10 sn video).
- Emniyet'in kendi sistemleri: POLNET, KGYS, araç takibi.

## 5. Sistem — güncel tasarım kararları (14 Aralık'ta eklenen/değişenler kalın)

Uçtan uca akış önceki notla aynı (Motor → AI-1 anlam → simülatörde puan → VY kelime puanı → toplam
0,7 anlam + 0,3 kelime → max-heap → harita → bilgi kartı → AI-5 birim önerisi → yönetici karar verir).
Renkler: KIRMIZI ≥ 75, TURUNCU 45–74, SARI < 45.

| Konu | Karar |
|---|---|
| Embedding | **bge-m3** (kullanıcı daha önce kullanmış, memnun). 1024 boyut → **PCA ile ~128 boyuta indirgeme + 8-bit**; kesin boyut (64/128/256) "tam boyutla aynı olayı bulma oranı" ölçülerek seçilecek. Embedding ve indirgeme motor katmanında (gerçek CPU), yalnızca benzerlik + skor simülatörde |
| Simülatör hızı | Python simülatörü yavaş; rapordaki ölçüt **çevrim sayısı**. Demo çağrısı ~1–3 sn kabul. **10 bin senaryo simülatörden geçmez**, Python referansıyla |
| Ses→metin ve LLM | **Groq'ta kalınıyor.** Belgeye "asıl kapsamda yerel modellere (faster-whisper, Ollama) geçilmeli" notları düşüldü (KVKK Md. 6 sağlık verisi, Md. 9 yurt dışı aktarım). AI-3 çağrı verisi işlemediği için bu kısıttan muaf |
| Ses→metin yedeği | **Kademeli: Groq → yerel Whisper → personelin vaka formu notu** |
| Puansız çağrı | **"Değerlendirme bekliyor" etiketiyle TURUNCU** (ne en alta ne en üste) |
| **Asılsızlık tahmini (YENİ)** | Sinyaller: **metin anlamı** (olay kütüphanesine "asılsız" sınıfı, BOM) + **arayan geçmişi** (hash + kayan pencere, VY). Model: **AI-2 lojistik regresyonun ikinci çıktısı** p_asılsız. Etki: **sadece işaret**, puan ve sıra değişmez, çağrı kapatılmaz |
| **Tekrar çağrı birleştirme (YENİ)** | Yer (KD-ağacı aralık sorgusu, ~300 m) + zaman (10 dk) + anlam benzerliği ve aynı olay türü. Tek kart, "N kişi aradı", puan düşmez (increase-key), asılsızlık olasılığı düşer, personel geri alabilir. **Union-Find + stack** (VY'ye yeni veri yapısı) |
| Mimari değişiklik | RMAC + RCLASS + scratchpad hâlâ **geçici**; belgede genel ifadeyle geçiyor. Kullanıcı RMAC'ı ve nokta çarpımı henüz bilmiyor (öğretilecek) |
| AI-3 başarısız olursa | **Elle yazılmış özel komutlu assembly** kullanılır; AI-3 başarı oranı raporda ayrıca verilir |
| Geliştirme yöntemi | **Artırımlı Model** (önce belge, sonra parça parça kodlama; ilk parça MVP). Kanban kullanılmıyor |
| Kalite hedefleri (1.5) | Doğru olay türü ≥ %80; **kaçırılan kritik çağrı = 0**; 128 vs 1024 uyumu ≥ %90; gerçek çağrıya yanlış asılsız etiketi ≤ %5; simülatör = RARS %100; birleştirme doğruluğu ≥ %90; bilgi kartı ≤ 2 sn; puan hesabı ≤ 60 bin çevrim; özel komut kazancı ≥ 3 kat |
| Lisanslar | bge-m3, Whisper, FastAPI, RARS: MIT; Leaflet: BSD-2; OSM: ODbL ("© OpenStreetMap katkıcıları" atfı şart) |

### VY'de sıfırdan yazılacak yapılar (güncel)
Kuyruk/ring buffer, trie/hash (çakışma çözümlü), max-heap + increase-key, min-heap, graf, Dijkstra/A*,
KD-ağacı/grid, merge/quick sort, bağlı liste, stack, **Union-Find (yeni)**, **kayan pencere sayacı (yeni)**.

### Kapsam dışı (1.3.2)
Gerçek GSM araması; konumun alınma yöntemi; kurum sistemleriyle entegrasyon (POLNET, ASOS, araç
takip); asılsız çağrıların otomatik kapatılması; gerçek kişisel veri; yerel modellere geçiş (prototipte);
telsiz/personel/mekân sorunları; 1M yük testi; ayrıntılı bütçe ve ticarileşme.

## 6. Kalan sorular
- **Kesin teslim tarihi** ve iki projenin aynı gün olup olmadığı (kullanıcı öğrenecek).
- Atama kuralı: birim yetmezse en riskli önce mi, toplam bekleme en az mı?
- Kelime araması (trie/hash) simülatörde de çalışsın mı? (perceptron vs 2-bit farkını görünür kılar)
- VY için dil şartı (Python yeterli mi)?
- Groq modelleri (Whisper sürümü, AI-3 ve AI-5 LLM'i).
- Belgedeki "ders hocaları" ifadesi "akademik danışmanlar" olsun mu?
- Proje kapsam dokümanı (aşağıda) yeni kararlarla **henüz güncellenmedi** (asılsızlık tahmini,
  birleştirme/Union-Find, bge-m3 + indirgeme, kademeli yedek, Artırımlı Model).

## 7. Dokümanlar ve ortam
- **Sistem analizi (güncel, Claude Doc):** https://claude.ai/artifact/25Zbna7FkaMYfaSocprQuV
- **Proje kapsam dokümanı (Claude Doc):** https://claude.ai/artifact/Jm9P4pE2SwFgbqBuwGAc83
- Eski UML sayfası (kısmen eski): https://claude.ai/artifact/XtifRwVCEcYXEZRG8mFBiN
- Ortam (Windows): repo `C:\BOM_calisma` (git → GitHub), Python **uv** (CPython 3.12), RARS 1.6
  (`java -jar araclar\rars1_6.jar`, Java Temurin 21). SASM kurulmadı.
- Repo içeriği: `b1_d1/oyuncak.py`, `b1_d2/bitler.py`, `b1_d3/cozucu.py`, `b2_d2/ders.md` + `dizi.asm`,
  `risc_cisc_ornekler/` (6 program RISC + x86), `riscv1.asm`.

## 8. Hocanın notları (BOM) — birebir (referans)
> Risc e cisc mimarilerini geliştir. Projede ikisinden birini geliştirerek veya yeni bir model
> oluşturarak yap. Veri ve komut setini ayırabiliriz. Assembly bil. Kendi mimarini geliştir.
> Örnek: Sağlık verileri ile ilgili bir arayüz, veri gider, hafızaya kaydolacağı zaman assembly'ye
> çevrilir, oradan işlemciye gider, veri akarken veriyi yöneten bir AI. İşlemci ve assembly arasına
> başka bir katman ekle. Assembly mimariye uygun olarak optimize edilsin. Karşılaştırma olsun.
> İşlemci mimarisini geliştir. Veri akımını simülasyon olarak göster.
> Sistemde yapay zeka olacak. Veri akımı simülasyon olarak gösterilecek. RISC mimarisini değiştir
> veya yeni bir mimari bul, çok zorda kalırsan düz RISC/CISC yap. Çıktı assembly'ye aktarılırken
> yapay zeka olacak. Assembly'den işlemciye giderken ki yol simüle edilecek.

Netleştirme: "assembly ile işlemci arasına katman" şart değil; mimaride herhangi bir yer değişebilir.
VY projesinde veri yapıları sıfırdan yazılmalı.

## 9. EK — 14 Aralık gece (v2'den sonra alınan kararlar)
**Yapılanlar (commit'li, push kullanıcıda):** `0cad7e0` test çağrılarına `bolum` (601 egitim / 200 dogrulama / 199 test;
30 elle çağrı test'te; grup ve aynı arayan bölünmez). `48f3514` `hazirlik/vektor_hazirla.py` + `veri/uretilen/`
(pca.npz, kutuphane_vektorleri.bin 52×128 int8 = 6656 B, kutuphane_etiketleri.json, vektor_bilgi.json).
Önbellek `veri/onbellek/ham_vektorler.npz` (ham 1024, float16, parmak izi = model + metinler sha256) gitignore'da.
Ayrıca `test_cagrilari_harita.png` (1000 çağrı Erzurum yol ağı üzerinde) kullanıcıya gönderildi.

**İlk ölçüm (doğrulama, 193 çağrı, 1-NN tür doğruluğu):** 1024 float %79,8 · 64: %74,6/%74,1(8bit) ·
**128: %76,7/%76,2(8bit)** · 256: %76,2/%76,2. Korunan bilgi %93,8, ölçek 217,5. bge-m3 yükleme 3,1 sn,
metin başına 97 ms (CPU, GPU yok). → 128 + 8-bit kararı doğrulandı.
**Bekleyen (kullanıcı "sonra bakalım" dedi, kafası karıştı):** kütüphaneye örnek ekleme (tür başına 6–8, önerilen)
veya tür ortalama vektörü; yanlış bilinen çağrıların incelenmesi (önbellek stage edilip incelenebilir).

**Tasarım kararları:**
- Kütüphane vektörleri = düz 2B dizi (52×128, int8, art arda) + etiket dizisi. Vektör veritabanı YOK
  (52 vektör için gereksiz, BOM/VY'yi kara kutuya sokar). Gerçek kurulumda geçmiş çağrı araması olursa düşünülebilir.
- KD-tree sadece konum için (2 boyut); vektörler için değil.
- Çağrı durumları (kullanıcının fikri): **bekliyor = max-heap**, **işlemde = hash (çağrı no → birim)**,
  **işlemden çıktı = arşiv listesi (`arsiv.jsonl`, sona ekleme)**. Kayıtların kendisi tek ana hash tabloda
  (çağrı no → kayıt); yapılar sadece numara tutar. Birleştirme bekleyen + işlemdeki çağrılarla yapılır
  (KD-tree bu ikisini içerir), arayan geçmişi arşivden beslenir.
- Hash tablo kendi yazımı: asal dolap sayısı, %75 dolulukta büyütme, tüm haneleri kullanan kural, zincirleme.
  Kullanıcıya vestiyer benzetmesiyle anlatıldı (1/11/111 çakışma örneği).
- Canlı sistem öğrenmez; yeni çağrılar bölüme girmez. Gerçek kurulumda kapanan vakalarla periyodik,
  insan kontrollü yeniden eğitim (KVKK) — sistem analizine not olarak düşülebilir.

**Optimizasyon planı (kodlamada yapılacak):** A1 bge-m3 açılışta yükle + ısıt · A2 kütüphane .bin önceden hazır ·
A3 normalize (karşılaştırmada bölme yok) · A4 Groq'a ~5 sn zaman sınırı → yerel Whisper · B4 toplu doğruluk testi
Python referansıyla, simülatörde 20–30 çağrı + eşitlik kontrolü · B5 yük testi metinle.
**Kurulum bekleyen:** yedek Whisper `large-v3-turbo` int8 (faster-whisper) indirilecek (kullanıcı onayladı);
çift bge-m3 kopyası (2,27 GB) silme önerildi, cevap yok. Üretilecek: `yol_grafi.json` (Dijkstra için önişlenmiş),
`asilsiz_model.json` (AI-2), `arsiv.jsonl`.

## 10. EK — 15 Aralık (proje ikiye ayrıldı)
**Karar:** 2 ayrı proje, 2 ayrı sistem analizi, 2 ayrı repo (varsayım: C:\BOM_calisma = BOM, yeni C:\VY_calisma = VY).
Mevcut Claude Doc sistem analizi (Bölüm 1–2) **VY'nin** olacak; VY'ye göre düzenlenecek (sadece sadeleştirme değil).
BOM için ayrı belge sonra yazılacak. Konu ikisinde de 112.
**Bağlantı:** VY puanlama adımında BOM'u dış servis olarak çağırır. Sözleşme önerisi (onay bekliyor):
giriş metin → çıkış {metin, olay_turu, anlam_puani, cevrim_sayisi}, ayrı HTTP servisi (örn. 127.0.0.1:8100).
BOM cevap vermezse VY sadece kelime puanıyla devam eder.
**Kullanıcının VY akışı (kabul edildi, eklemelerle):** 112 aranır → ses→metin (VY'de) → kaydedilir →
paralel: BOM'a yollanır + kelime risk skoru → toplam puan/renk/çelişki → asılsızlık → birleştirme →
yönlendirmeyi bekler (increase-key) → yönlendirici ekranı → sistem en iyi 3 birimi önerir → ekip atar →
birim ekranı → işlemde → dönüt → arşiv. Dosyalar: VY_akisi.drawio, BOM_akisi.drawio, VY_veri_haritasi.drawio
(kullanıcıya gönderildi). Diyagram sayfası: https://claude.ai/artifact/F4AXr9WAVbeZNwF8FhCX5Z (alt kısmı eski ortak tasarım).
**Yerel modeller:** Groq bırakılıyor. faster-whisper large-v3-turbo (kurulu), bge-m3 (kurulu), LLM için Ollama
(qwen2.5-coder:7b önerildi). GPU: RTX 3050 Laptop 4 GB; CUDA'lı PyTorch kurulumu bekliyor (pyproject'e cu130 index, onay yok).
**VY hocasının zorunlu şartı:** seçmeli sıralama, eklemeli sıralama, Big-O, önbellekleme.
- Seçmeli sıralama: en iyi 3 birim (kısmi, O(k·n)).
- Eklemeli sıralama: yönetici ekran listesi (neredeyse sıralı) + arşiv (zamana göre).
- **ÖNBELLEK YERİ (kesin): LRU ROTA ÖNBELLEĞİ** — sevk adımında. Anahtar (birimin bulunduğu düğüm, olay yeri düğümü)
  → en kısa yol + süre. Hash + çift bağlı liste, O(1). Önbellekte yoksa Dijkstra/A* çalışır, sonucu yazar; dolunca
  en uzun süre kullanılmayan atılır. Gerekçe: birleşen çağrılar aynı noktayı ister, kart tekrar açılır, merkezde aynı
  caddeler; birimler hareket ettiği için tüm yollar önceden hesaplanamaz. Ölçüm: isabet oranı, önbellekli/önbelleksiz süre,
  boyut denemesi 16/64/256. Ek olarak "önhesaplama" diye anılacak: yol_grafi.json ve ekran listesi. (İşlemci cache'i BOM konusu, ayrı.)
- Big-O tablosu her yapı için sistem analizine girecek + 10K yük testinde ölçüm.
**Kalıcılık:** veritabanı yok; çalışırken bellek yapıları, diskte JSON (açılışta okunan) + arsiv.jsonl.
Öneri (onay bekliyor): olaylar.jsonl işlem günlüğü (WAL), çökünce yeniden oynatılarak yapılar kurulur.
UML sınıf diyagramı yerine VY'de ana diyagram veri haritası; şablonda UML başlığı varsa kısa ek olarak kalır.
Eşzamanlılık önerisi: tek sıra + üstlenme ("İnceleniyor" 4. durum, onay yok) + sürüm numarası; test: 5 sahte yönetici aynı ambulans → 1 kabul 4 ret.
**BOM hocasının ek notları (15 Ara):** sosyal/güncel alan, 5 aşama mantığı sosyal olaya eşlenmeli, RISC/CISC karşılaştırması,
benchmark + performans analizi, assembly. Kabul edilen: 5 aşama ↔ 112 eşleme tablosu (anlatım), RISC / CISC / hibrit
karşılaştırması (deney; simülatörde mimari seçimi ayarı, canlıda hibrit), benchmark: normal gün 1000 çağrı + afet (deprem) senaryosu 10K.
Bunlar akış şemasında değil, BOM analizinin test/performans bölümünde. BOM girişi artık METİN (ses→metin VY'de).
AI-2 (lojistik regresyon) VY'den çıkarılması önerildi; AI-5 VY'de isteğe bağlı. Ses örnekleri sorunu kalktı (BOM metin alıyor).

## 11. EK — 15 Aralık öğleden sonra (VY ekranları)
**VY ekranları (kabul):** 1 Arayan uygulaması (giriş yok, mikrofon + konum) · 2 Giriş ekranı (rolüne göre yönlendirir) ·
3 Çağrı karşılayıcı (metni görür/düzeltir/elle yazar; BOM yedek yolu) · 4 Yönlendirici (bekleyen liste eklemeli sıralı +
Leaflet harita + bilgi kartı + en iyi 3 birim + atama + geri al + işlemde) · 5 Birim ekranı (TEK sayfa, içerik giriş yapan
birime göre; türe özel küçük alan; "olaydaki diğer birimler") · 6 Test ve ölçüm paneli (akıt, afet senaryosu, LRU isabet,
sıralama karşılaştırma, genel durum özeti). Karşılayıcı ile yönlendirici AYRI (kullanıcı: "olabildiğince kullanılabilir").
Kullanıcı yönetimi ekranı yok (hazırlık betiği). BOM: 1 simülasyon görüntüleyici.
**Yetki:** süzme MOTORDA yapılır (ekranda gizlemek değil). Kural tablosu önerildi (onay bekliyor): olay türü/adres/renk/rota/
güvenlik uyarısı/diğer birimlerin tür-konum-durumu herkese; hasta bilgisi sadece ambulans; şüpheli/suç ayrıntısı sadece polis;
arayan numarası ve asılsızlık geçmişi sadece yönlendirici. Yetki tablosu = hash (rol → alanlar). KVKK Md.4 ölçülülük.
**Şifre doğrulama (kabul edildi):** pbkdf2_hmac + kullanıcıya özel tuz, kullanicilar.json (gitignore, hazırlık betiği üretir),
oturum anahtarı (secrets) → hash tablosu {kullanıcı, rol, bitiş ~8 saat}, 5 dk'da 5 yanlışta kilit (kayan pencere).
Analize not: gerçekte kurum kimlik sistemi + iki aşamalı doğrulama.
**HTTPS (sonraya bırakıldı):** öneri mkcert (yerel) + sunumda yedek Cloudflare Tunnel; mikrofon ve şifre için gerekli (LAN'da).
**Kullanılabilirlik ilkeleri (kabul):** en az tıklama (önerilen birim tek tık), klavye kısayolları (N/1–3/Enter/Esc),
renk + yazı + simge, kritik çağrıda SADECE görsel uyarı (yanıp sönme) — **SES ÇALMA YOK** (kullanıcı istemedi),
geri alınabilirlik (atama/birleştirme, yığın), canlı güncelleme (WebSocket), durum etiketleri, açık hata mesajları,
büyük/okunaklı/Türkçe (birim ekranı tablet/telefon).

## 12. EK — 15 Aralık 14:20 (planlama cevapları)
Teslim tarihleri: belli değil. VY hocasının tam şart listesi: yok (bilinen: sıralama/seçmeli/eklemeli/Big-O/önbellek).
**Teslim biçimi: CANLI DEMO + CANLI SUNUM** (iki ders). Kabul ölçütü yok: "yapılabilen en iyisi".
Kabul: olaylar.jsonl (WAL) · yetki kural tablosu · repolar ayrı · hastane verisi indirilecek · demo kullanıcıları gerektikçe ·
10K üretici sonra · risk planı sistem analizinde. Açıklama istenenler: VY–BOM sözleşmesi, "İnceleniyor", AI-2/AI-5.
Sıradaki iş: ekran taslakları (yönlendirici ekranından başlanarak).
**15 Ara 14:25:** VY–BOM sözleşmesi KABUL (sabit biçimde gider, sabit biçimde gelir). "İnceleniyor" kilidi **30 sn**
(60 değil). Ekran taslakları (Design canvas): https://claude.ai/artifact/WuQEbxN12FRJobGBmJqnTF — Yönlendirici,
Karşılayıcı, Birim (telefon), Arayan (telefon), Giriş, Test paneli. AI kapsamlarının tam listesi istendi, konuşulacak.
**15 Ara 14:31:** AI-2 VY'de KALIYOR (kullanıcı: "en işlevsel AI'lardan biri"). Asılsız olasılığı, asılsız etiketli METİNLERDEN
öğrenilecek (lojistik regresyon, sıfırdan; eğitim 601 / doğrulama 200 / test 199 bölümleri). Arayan geçmişi kuralı "düz kodlama".
Açık: özellikler sadece metin mi, metin + arayan geçmişi mi (öneri: ikisi birden, geçmiş modele özellik olarak girsin). Sadece işaret koyar, puan/sırayı değiştirmez.
**15 Ara 14:36:** BOM'da **Seçenek A** kabul: bge-m3 (hazır, "göz") + KENDİ SINIFLANDIRICIMIZ ("beyin", AI-6): 128 boyutlu
8-bit vektörden 18 olay türü; sıfırdan yazılıp eğitim bölümü + kütüphane ile eğitilir; ağırlıklar 18×128 int8 (~2,4 KB);
ÇIKARIM BİZİM İŞLEMCİMİZDE assembly ile (çarp-topla = aynı özel komut); 52 örnek yerine 18 çarpım. Risk puanı softmax yerine
logit/arama tablosuyla. Doğruluk 1-NN (%76,2) ile doğrulama bölümünde karşılaştırılacak. Hız/maliyet tahmini kullanıcıya verildi.
