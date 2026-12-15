**Acil Çağrı Verisi İçin Özelleştirilmiş İşlemci ve Veri Akışı Simülasyonu (BOM projesi) – sistem analizi ve tasarımı (taslak)**

1. **PLANLAMA**

   **1.1. mevcut adımların alt adımlarının belirlenmesi ve açıklanması**

   **1.1.1. bilgilerin toplanması**

**1.1.1.1. belge incelemesi**

**Acil çağrı verisini işleyen işlemci için yapılan belge incelemesi**

Bu sistemin amacı, acil çağrı metnini anlamlandıran hesabı kendi tasarladığımız bir işlemcide hızlı ve verimli yapmaktır. Bu nedenle inceleme iki gruptan oluşur: işlemci mimarisi ve yapay zekâ kaynakları (sistemin nasıl kurulacağı) ve 112 kaynakları (sistemin hangi veriyi, hangi koşullarda işleyeceği). İnceleme 15 Aralık 2026 tarihinde yapılmıştır.

**A. Mimari ve yapay zekâ kaynakları**

| # | Tür | Kaynak | Bakılan bölüm | Sistemimize katkısı |
| --- | --- | --- | --- | --- |
| 1 | Standart | [RISC-V Komut Seti Spesifikasyonu (Unprivileged ISA)](https://riscv.org/specifications/) | Temel tamsayı komutları (RV32I), komut formatları, özel komutlar için ayrılmış alan | Komut setimizin tabanı; özel komutun hangi kodlama alanına ekleneceği |
| 2 | Makale | [Hennessy, J. ve Patterson, D. (2019). A New Golden Age for Computer Architecture. Communications of the ACM, 62(2)](https://doi.org/10.1145/3282307) | Alana özgü mimariler (domain-specific architectures), açık komut setleri | Genel amaçlı işlemciye belirli bir iş için komut ekleme fikrinin gerekçesi |
| 3 | Makale | [Jouppi, N. ve diğ. (2017). In-Datacenter Performance Analysis of a Tensor Processing Unit. ISCA](https://arxiv.org/abs/1704.04760) | 8-bit çarp-topla birimleri, çıkarım (inference) için özelleşmiş donanım | Özel komutumuzun gerçek dünyadaki karşılığı: yapay zekâ hesabını 8-bit sayılarla hızlandıran donanım |
| 4 | Makale | [Jacob, B. ve diğ. (2018). Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference. CVPR](https://arxiv.org/abs/1712.05877) | 8-bit tamsayı gösterimi, 32-bit toplayıcı | Vektörlerin 8-bit'e çevrilmesi ve çarpımların 32-bit yazmaçta toplanması |
| 5 | Makale | [Chen, J. ve diğ. (2024). BGE M3-Embedding: Multi-Lingual, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation](https://arxiv.org/abs/2402.03216) | Modelin dil desteği ve yoğun (dense) vektör çıktısı | Anlam modelimizin (AI-1) çok dilli olması; şiveli ve yabancı dildeki çağrılar |
| 6 | Makale | [Jiménez, D. A. ve Lin, C. (2001). Dynamic Branch Prediction with Perceptrons. HPCA-7, 197–206](https://people.engr.tamu.edu/djimenez/pdfs/hpca7_dist.pdf) | Perceptron tahmincinin yapısı, 2-bit sayaçla karşılaştırma | Dallanma tahmincimizin (AI-4) tasarımı ve karşılaştırma yöntemi |
| 7 | Makale | [Blem, E., Menon, J. ve Sankaralingam, K. (2013). Power Struggles: Revisiting the RISC vs. CISC Debate on Contemporary ARM and x86 Architectures. HPCA](https://doi.org/10.1109/HPCA.2013.6522302) | RISC ve CISC karşılaştırma yöntemi ve sonuçları | RISC / CISC / hibrit karşılaştırmamızın nasıl yapılacağı |
| 8 | Ders kitabı | Patterson, D. ve Hennessy, J. Computer Organization and Design: RISC-V Edition | Tek çevrimli veri yolu, 5 aşamalı pipeline, hazard, forwarding, dallanma tahmini, cache | Simülatörün yapısı |
| 9 | Tez | [Tan, Ö. (2025). Acil Çağrı Merkezine Gelen Çağrıların Doğal Dil İşleme Yöntemleri ile Sınıflandırılması: Bilecik 112 Acil Çağrı Merkezi Örneği. Bilecik Şeyh Edebali Üniversitesi](https://acikkaynak.bilecik.edu.tr/bitstreams/2524074d-5a1f-4258-a09d-61b01184ca65/download) | Kullanılan yöntemler ve sonuçlar | Türkçe 112 metinlerinin yapay zekâ ile sınıflandırılmasına en yakın çalışma; sınıflandırıcımız (AI-6) için karşılaştırma tabanı |

**B. Sistemin işleyeceği veriye ilişkin 112 kaynakları**

| # | Kaynak | Sistemimize katkısı |
| --- | --- | --- |
| 10 | [112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği](https://www.memurlar.net/haber/468058/112-acil-cagri-merkezleri-gorev-ve-calisma-yonetmeligi.html) (RG 16.05.2014, sayı 29002), Md. 12 ve 22 | Çağrının ne olduğuna çağrı alıcının karar verdiği an (Md. 12) sistemin desteklediği andır; kişisel bilgiler gizlidir (Md. 22) |
| 11 | [2026 Cumhurbaşkanlığı Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497) (haber aracılığıyla) | Yılda ~97 milyon çağrı; işlenecek veri hacminin ölçeği ve benchmark büyüklüğü |
| 12 | [Bahadır, M. ve İnce, C. (2024). Afet ve Risk Dergisi, 7(2)](https://dergipark.org.tr/en/download/article-file/3409853) | Şive, dil ve panik sorunları: kelime aramak yerine anlamı yakalayan bir modele ihtiyaç |
| 13 | [Erzurum 112 merkezi açıklaması](https://www.mynet.com/acil-cagrilarin-tek-merkezde-toplanmasi-vakalara-mudahaleyi-hizlandirdi-180104886501) | Ekip çıkış süresi 80 sn, hedef 60 sn: işleme süresinin saniyenin altında kalması gerekir |
| 14 | 6698 sayılı KVKK, Md. 6 ve 9 | Çağrı metni sağlık verisi içerir; modellerin yerel çalışması gerekir |

**Kaynaklardan çıkarılan tasarım bulguları**

- Genel amaçlı işlemcilerin hızlanması yavaşlamıştır; belirli bir işe özel donanım eklemek güncel ve geçerli bir yoldur (kaynak 2 ve 3). Özel komut fikrimiz bu eğilime dayanır.
- Yapay zekâ çıkarımı 8-bit tamsayılarla, toplamlar daha geniş bir yazmaçta tutularak doğruluk kaybı az olacak şekilde yapılabilir (kaynak 3 ve 4). Kendi ölçümümüz de bunu destekler: 8-bit'e geçiş yalnızca 0,5 puan kaybettirmiştir.
- Perceptron tabanlı dallanma tahmini donanımda uygulanabilir ve 2-bit sayaçla karşılaştırılarak değerlendirilir (kaynak 6).
- Güncel çalışmalar, komut setinin RISC ya da CISC olmasının tek başına belirleyici olmadığını, mikro mimarinin de etkili olduğunu göstermektedir (kaynak 7). Bu nedenle üç mimari aynı simülatörde, aynı bellek ve pipeline koşullarında karşılaştırılacaktır.
- 112 çağrılarında şive ve panik nedeniyle kelimeye dayalı yöntemler yetersiz kalır (kaynak 12); çok dilli bir anlam modeli gerekir (kaynak 5).

**İncelemenin sınırları**

- 112 merkezlerinin kullandığı donanım ve yazılımın teknik ayrıntıları kamuya açık değildir.
- Özel komutun gerçek bir çipteki alan ve enerji maliyeti bu projede ölçülmez; yalnızca çevrim sayısı üzerinden değerlendirilir.
- İstatistik ve süre bilgileri haber kaynaklarından alınmıştır.

**1.1.1.2. yüz yüze görüşme**

**Acil çağrı verisini işleyen işlemci için yüz yüze görüşme**

Proje süresince 112 merkezlerinde, donanım üreticileriyle ya da işlemci tasarımcılarıyla doğrudan görüşme yapılamamıştır.

Yayımlanmış görüşmelerden bu sistem için çıkan bulgu şudur: 112 personeli panik hâlindeki arayanlardan, şive ve dil sorunlarından söz etmektedir ([Bahadır ve İnce, 2024](https://dergipark.org.tr/en/download/article-file/3409853)). Bu bulgu, metnin kelimelerine değil anlamına bakan bir model kullanılmasının temel gerekçesidir. Personelin iş akışına ve sevk sürecine ilişkin diğer bulgular VY sisteminin konusudur.

**1.1.1.3. PAYDAŞ GÖRÜŞMESİ**

Paydaşlarla doğrudan görüşme yapılmamıştır. Paydaş analizi, 1.1.1.1'de incelenen kaynaklardan derlenmiştir.

| Grup | Paydaş | Beklentisi | Sistemimizde karşılığı |
| --- | --- | --- | --- |
| Doğrudan kullanıcı | VY sistemi (çağrı yönetimi ve sevk) | Her çağrı için hızlı, doğru ve sabit biçimli sonuç | {metin, olay türü, anlam puanı, çevrim sayısı}; cevap süresi ≤ 0,5 sn |
| Dolaylı kullanıcı | Çağrı alıcı ve yönlendirici | Çağrının ne olduğunu hızlı ve doğru görmek (Md. 12, 14) | VY'nin bilgi kartında olay türü ve anlam puanı |
| Teknik | Kurumun bilgi işlem birimi | Az kaynakla çalışan, kurum içinde barındırılabilen bir sistem | 128 boyut, 8-bit sayılar, küçük ekran kartında çalışan model, yerel modeller |
| Teknik | İşlemci ve donanım tasarımcıları | Bir mimari değişikliğin etkisini ölçülebilir biçimde görmek | RISC / CISC / hibrit karşılaştırması, çevrim ve CPI ölçümleri |
| Dış | Arayan vatandaş | Derdinin, nasıl anlatırsa anlatsın, doğru anlaşılması | Şive ve paniğe dayanıklı anlam modeli |
| Düzenleyici | İçişleri Bakanlığı, KVKK | Kişisel ve sağlık verisinin kurum dışına çıkmaması (Md. 22; KVKK Md. 6, 9) | Tüm modeller yerel; servis metni saklamaz |

**1.1.1.4. mevcut sistemin takip edilmesi(gözlem)**

112 Acil Çağrı Merkezlerinde mevcut sistemin takibi (gözlem) yapılmamıştır. Mevcut iş akışı 1.1.1.1'deki belgelerden çıkarılmıştır.

**1.1.2.  fizibilite ve risk değerlendirme raporu**

**1.1.2.1. mantıksal fizibilite**

**Problemin doğrulanması**

Mevcut 112 sisteminde çağrının ne olduğuna çağrı alıcı karar verir (Yönetmelik Md. 12). İncelenen kamuya açık belgelerde metinden olay türünü otomatik çıkaran bir sistem bulunmamıştır. Kararı zorlaştıran etkenler:

- [2026 Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497)'na göre çağrıların yalnızca %37,58'i asıllıdır; %28,83'ü asılsız çıkmış, %33,59'u anons sırasında kapanmıştır.
- Personel panik hâlindeki arayanlardan, şive ve dil sorunlarından söz etmektedir ([Bahadır ve İnce, 2024](https://dergipark.org.tr/en/download/article-file/3409853)). Kelime aramaya dayalı bir yöntem bu cümleleri kaçırır; anlamı yakalayan bir model gerekir.
- Afet anlarında çağrı sayısı kısa sürede katlanır; her çağrının hızlı ve az kaynakla işlenmesi gerekir.

**Çözümün işlevsel uygunluğu**

Sistem, çağrı metnini anlam sayılarına (vektör) çeviren bir yapay zekâ modeli ile bu sayılardan olay türünü belirleyen ve kendi eğittiğimiz bir sınıflandırıcıdan oluşur. Sınıflandırıcı, bu iş için tasarladığımız işlemcide assembly ile çalışır. Böylece hem çağrının anlamı çıkarılır hem de bu hesabın işlemci düzeyinde nasıl hızlandırılabileceği ölçülür. Sonuç, çağrıları yöneten VY sistemine sabit biçimde gönderilir.

**Hedef ile çözümün tutarlılığı**

| Hedef | Çözümdeki karşılığı |
| --- | --- |
| Çağrının ne olduğunu kelimelerden bağımsız anlamak | bge-m3 anlam modeli (AI-1) ve kendi sınıflandırıcımız (AI-6) |
| Hesabı hızlı ve verimli yapmak | Benzerlik hesabını hızlandıran, işlemciye özel olarak eklenen komut; 128 boyut ve 8-bit sayılar |
| Mimarinin etkisini kanıtlamak | Aynı programın RISC, CISC ve hibrit mimaride çevrim sayılarıyla karşılaştırılması |
| İşlemcinin boşa beklemesini azaltmak | Yapay zekâ tabanlı dallanma tahmini (AI-4, perceptron) |
| Programı mimariye uygun yazmak | Yapay zekâ ile assembly üretimi ve optimizasyonu (AI-3) |

**Varsayımlar**

- Elle üretilen olay örnekleri ve test çağrıları gerçek çağrı çeşitliliğini yeterince temsil eder.
- 128 boyuta indirilmiş ve 8-bit'e çevrilmiş vektörler, tam boyuta yakın doğruluk verir (ilk ölçüm: 1024 boyut %79,8, 128 boyut 8-bit %76,2).
- Python ile yazılan bir simülatör, işlemcinin davranışını çevrim düzeyinde doğru taklit eder.

**Fayda mantığı (ön analiz)**

Olay türünün hızlı ve doğru belirlenmesi aciliyet kararını kısaltır. İşlemci düzeyindeki hızlanma, aynı donanımla daha çok çağrının işlenmesini sağlar; bu özellikle afet anındaki çağrı patlamasında önemlidir.

**1.1.2.2. TEKNİK FİZİBİLİTE**

**Mevcut altyapıya genel bakış**

112 merkezleri İçişleri Bakanlığı'nın geliştirdiği Yeni Nesil 112 yazılımıyla ve genel amaçlı sunucularla çalışır. Önerilen sistem bu altyapının yerine geçmez; tek bir dizüstü bilgisayarda çalışan bağımsız bir prototiptir. Tasarlanan işlemci gerçek bir çip değil, yazılımla taklit edilen (simüle edilen) bir işlemcidir.

**Donanım ve ağ gereksinimleri (ön değerlendirme)**

- Anlam modeli (bge-m3) ve yerel LLM (AI-3), 4 GB belleğe sahip bir dizüstü ekran kartında (RTX 3050) çalışır. Simülatör ve servis sıradan işlemcide çalışır.
- İnternet yalnızca modellerin bir kez indirilmesi için gereklidir. Çağrı verisi bilgisayardan dışarı çıkmaz.
- Özel donanım gerekmez; işlemciye eklenen özel komut gerçek bir çipte değil, simülatörde çalışır.

**Sistemin katmanları**

| Zaman | Katman | Ne yapar |
| --- | --- | --- |
| Hazırlık (bir kez) | Vektör hazırlığı | Örnek metinler bge-m3 ile vektöre çevrilir, PCA öğrenilir (1024 → 128) |
| | Sınıflandırıcı eğitimi (AI-6) | 18 olay türü için 18 × 128 ağırlık öğrenilir, 8-bit'e çevrilir (~2,4 KB) |
| | Program üretimi (AI-3) | Yerel LLM, sınıflandırıcının hesabını yapan assembly programını yazar; Python referansıyla aynı sonucu verdiği test edilir |
| | Assembler | Assembly metni makine koduna çevrilir |
| Her çağrı | Veri hazırlama | Metin → bge-m3 → PCA → 128 adet 8-bit sayı |
| | Belleğe yükleme | Vektör simülatörün veri belleğine yazılır |
| | İşlemci | Program 5 aşamalı boru hattında (getir, çöz, hesapla, bellek, yaz) çalışır; her olay türü için bir skor çıkar, en yükseği seçilir |
| | Sonuç | {metin, olay türü, anlam puanı, çevrim sayısı} VY'ye gönderilir |

**Yazılım entegrasyon noktaları**

| Bağlantı | Yöntem | Not |
| --- | --- | --- |
| VY → BOM servisi | Yerel HTTP | Giden: çağrı metni. Dönen: {metin, olay türü, anlam puanı, çevrim sayısı} |
| Servis → bge-m3 | Python çağrısı | Ekran kartında |
| Servis → simülatör | Python çağrısı | Program ve veri belleğe yüklenir, sonuç yazmaçtan okunur |
| Simülatör → görüntüleyici | Kayıt (iz) dosyası | Komutların aşama aşama akışı gösterilir |
| Simülatör ↔ RARS | Elle karşılaştırma | Temel komutların sonuçları RARS ile doğrulanır |

**Veri yönetimi (ön taslak)**

Veritabanı kullanılmaz. Olay kütüphanesi ve test çağrıları JSON dosyalarında, PCA ve sınıflandırıcı ağırlıkları ikili (binary) dosyalarda saklanır. Ham vektörler, testlerin her seferinde yeniden hesaplanmaması için önbellek dosyasında tutulur. Simülatörün belleği komut belleği ve veri belleği olarak ayrılabilir (Harvard yapısı; kesin karar teori aşamasından sonra verilecektir).

**Performans ve ölçeklenebilirlik**

- Benchmark setleri: normal gün (1000 test çağrısı) ve afet senaryosu (kısa sürede 10 bin çağrı).
- Simülatör Python'da yazıldığı için yavaştır (saniyede ~100 bin çevrim tahmini). Bu nedenle toplu testler aynı hesabı yapan Python referansıyla yapılır; simülatör canlı demoda ve 20–30 çağrılık örneklerde kullanılır. Mimari karşılaştırmada ölçüt, simülatörün gerçek çalışma süresi değil, çevrim sayısıdır.
- Tahmini çevrim sayısı (bir çağrı, 18 olay türü): RISC ~22.600, CISC ~7.300, hibrit ~3.900.

**Felaket kurtarma ve süreklilik (teknik hazırlık)**

| Arıza | Yedek çözüm |
| --- | --- |
| Simülatör hata veriyor | Aynı sonucu Python referansı üretir; servis cevap vermeye devam eder |
| bge-m3 yüklenemiyor | Servis "anlam puanı yok" döner; VY yalnızca kelime puanıyla devam eder |
| AI-3 doğru program üretemiyor | Elle yazılmış assembly programı kullanılır |
| Servis tamamen çöküyor | VY bunu fark eder ve yedek yolla çalışır; BOM'un çökmesi 112 akışını durdurmaz |

**1.1.2.3. TEKNOLOJİK FİZİBİLİTE**

**Seçilen teknolojiler ve alternatifleri**

| İhtiyaç | Seçim | Değerlendirilen alternatif | Gerekçe |
| --- | --- | --- | --- |
| Anlam modeli (AI-1) | bge-m3 (yerel, çok dilli) + PCA ile 128 boyut + 8-bit | multilingual-E5, API tabanlı embedding | Türkçede yeterli bulunmuştur; internetsiz çalışır; ölçümde 128 boyut 8-bit, 1024 boyuta göre yalnızca 3,6 puan kaybettirmiştir |
| Karar veren model (AI-6) | Sıfırdan yazılmış sınıflandırıcı (18 olay türü) | En yakın örnek yöntemi (52 örnek) | Kendi verimizle eğitilir; 52 yerine 18 hesap yapar; bizim işlemcimizde çalışır |
| Kod üretimi (AI-3) | Ollama + yerel kod modeli (ör. qwen2.5-coder) | Bulut LLM | İnternet ve kota gerektirmez; program bir kez üretilir |
| Dallanma tahmini (AI-4) | Sıfırdan yazılmış perceptron | Yalnızca 2-bit sayaç | Yapay zekânın işlemcinin içinde kullanımını gösterir; 2-bit ile karşılaştırılır |
| Komut seti tabanı | RISC-V (RARS ile doğrulama) | x86, MIPS | Açık standarttır ve yeni komut eklenmesine izin verir |
| Simülatör ve servis | Python | C | Ölçüt çevrim sayısıdır, simülatörün kendi hızı değildir; yapay zekâ kodu da Python'dadır |
| Görüntüleyici | Web sayfası | Masaüstü uygulaması | Kolay paylaşılır, sunumda doğrudan açılır |

**Mevcut yetkinlik ve eğitim ihtiyacı**

| Alan | Durum | İhtiyaç |
| --- | --- | --- |
| Python (temeller dahil), FastAPI, git, bge-m3 | Var | — |
| Sayı sistemleri, bit işlemleri | Öğreniliyor | Kodlamadan önce tamamlanmalı |
| RISC-V assembly, pipeline, hazard, dallanma tahmini, cache | Öğreniliyor | Teori oturumları |
| PCA, sınıflandırıcı, perceptron, LLM ile kod üretimi | Yeni | Yapay zekâ teorisi oturumu |

**Tedarikçi durumu ve riskler**

- Tüm modeller ve araçlar yereldir; dış bir servise ya da kotaya bağımlılık yoktur.
- Ekran kartının belleği 4 GB'tır. LLM (7B) bu belleğe tam sığmaz, bir kısmı işlemcide çalışır; program yalnızca bir kez üretildiği için bu yavaşlık kabul edilebilir.

**Lisans ve maliyet**

Kullanılan tüm bileşenler açık kaynaktır; lisans maliyeti 0 TL'dir. Lisans koşulları 1.7.1.2'de ayrıntılı incelenmiştir.

**1.1.2.4. OPERASYONEL FİZİBİLİTE**

**İş akışı ve süreç değişiklikleri**

Sistem doğrudan personel tarafından kullanılmaz; VY sisteminin arkasında çalışan bir servistir. Personel sonucunu VY'nin bilgi kartında, anlam puanı ve olay türü olarak görür.

| Mevcut adım | Sistemle birlikte |
| --- | --- |
| Çağrı alıcı olayın ne olduğunu dinleyerek anlar | Konuşma metninden olay türü ve anlam puanı otomatik çıkar |
| Şiveli ya da panik hâlindeki ifadeler yanlış anlaşılabilir | Anlam modeli kelimelerden bağımsız olarak benzer anlamı bulur |

Yönetmelikteki roller (Md. 12, 14) değişmez. Yeni bir rol ya da kadro gerekmez.

**Kullanıcı etkisi ve kabul potansiyeli**

- Personel için görünen tek değişiklik, karttaki anlam puanı ve olay türüdür.
- Teknik kullanıcılar (geliştirici, sistem yöneticisi) simülasyon görüntüleyicisi üzerinden işlemcinin çalışmasını ve ölçümleri izler.

**Organizasyonel yapıya etkisi**

Kurumların kendi sistemleri ve iş akışları değişmez.

**Operasyonel kaynak gereksinimleri**

- Olay kütüphanesinin güncel tutulması ve sınıflandırıcının yeniden eğitilmesi.
- Mimari ya da komut seti değişirse assembly programının yeniden üretilmesi (AI-3) ve testten geçirilmesi.

**Destek ve bakım (genel çerçeve)**

- Olay kütüphanesine yeni örnek eklendiğinde vektör hazırlığı ve eğitim betikleri yeniden çalıştırılır (birkaç dakika).
- Sınıflandırıcının doğruluğu her yeniden eğitimde doğrulama bölümünde ölçülür.

**Operasyonel riskler**

| Risk | Önlem |
| --- | --- |
| Gerçek bir acil çağrının yanlış olay türüne atanması | Sonuç yalnızca öneridir; VY'de kelime puanı ikinci kanal olarak çalışır; son kararı personel verir |
| Servisin geç cevap vermesi | VY zaman sınırı koyar ve yedek yolla devam eder |
| Simülatörün hatalı sonuç üretmesi | Python referansıyla birebir karşılaştırma testleri |

**1.1.2.5. EKONOMİK FİZİBİLİTE**

**Maliyet tahmini (prototip)**

| Kalem | Maliyet | Not |
| --- | --- | --- |
| Donanım | 0 TL | Mevcut dizüstü bilgisayar kullanılır |
| Yazılım ve lisans | 0 TL | Açık kaynak bileşenler ve yerel modeller (bkz. 1.1.2.3) |
| İnsan emeği | 1 kişi × 14 gün | Proje tek kişilik ekip tarafından yürütülür; projenin tek gerçek maliyet kalemidir |

**Yinelenen (işletme) maliyetler**

- Prototipte yinelenen maliyet yoktur; tüm modeller yerel çalışır.
- Gerçek kullanımda kurum içinde ekran kartlı bir sunucu gerekir. Tasarlanan işlemci gerçek bir çipe dönüştürülürse üretim maliyeti oluşur; bu, projenin kapsamı dışındadır.

**Fayda analizi**

*Niteliksel faydalar:* çağrının ne olduğunun daha hızlı ve tutarlı anlaşılması; aynı donanımla daha fazla çağrı işlenmesi (işlemci düzeyinde hızlanma).

*Örnek hesap (varsayıma dayalı):* Türkiye'de bir yılda yaklaşık 97 milyon çağrı gelmekte, bunların %37,58'i (yaklaşık 36,5 milyon) asıllı çağrı olmaktadır ([2026 Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497)). Her asıllı çağrıda yalnızca 1 saniye kazanılırsa, bu yılda yaklaşık 10 bin personel-saatine karşılık gelir. Bu bir ölçüm değil, ölçeği gösteren bir hesaptır; gerçek kazanç test edilmeden bilinemez.

**1.1.2.6. YASAL FİZİBİLİTE**

**İlgili mevzuat**

| Mevzuat | Projeyle ilgisi |
| --- | --- |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller (Md. 12, 14) ve gizlilik (Md. 22). Sistem bu rolleri değiştirmez, yalnızca olay türü önerir |
| 6698 sayılı KVKK, Md. 6 – Özel nitelikli kişisel veriler | Çağrı metninde sağlık verisi yer alır (ör. "kalp krizi", "kan kaybı"). Sağlık verisi özel nitelikli kişisel veridir ve yalnızca Kanun'un 6. maddesinde sayılan sınırlı hâllerde işlenebilir ([KVKK rehberi](https://www.kvkk.gov.tr/Icerik/8364/Ozel-Nitelikli-Kisisel-Verilerin-Islenme-Sartlari)) |
| 7499 sayılı Kanun (RG 12.03.2024) | KVKK'nın 6. maddesindeki işleme şartlarını AB Genel Veri Koruma Tüzüğü ile paralel olacak şekilde yeniden düzenlemiştir ([kaynak](https://www.erdem-erdem.av.tr/bilgi-bankasi/kisisel-verilerin-korunmasi-kanununda-degisiklik)) |
| 6698 sayılı KVKK, Md. 9 – Yurt dışına aktarım | Tüm modeller yerel çalıştığı için çağrı verisi yurt dışına aktarılmaz |
| Lisanslar (açık kaynak kütüphaneler ve modeller) | 1.7.1.2'de ayrıntılı ele alınacaktır |

**Yasal uyumluluk (ön değerlendirme)**

- Prototip mevzuata uyumludur: Testlerde gerçek çağrı ya da gerçek kişisel veri kullanılmaz. Tüm test çağrıları ve olay örnekleri elle üretilmiş kurgusal metinlerdir.
- Gerçek kullanımda sağlık verisi işlenir. Veri kurum içinde kalır; sistem metni işler ve saklamaz.

**Yasal riskler**

| Risk | Önlem |
| --- | --- |
| Eğitim verisinde gerçek kişisel veri kullanılması | Yalnızca kurgusal veri kullanılır |
| Yapay zekâ önerisi nedeniyle bir vakanın gecikmesi (sorumluluk) | Sistem karar vermez, öneri sunar; son karar ve sorumluluk personeldedir. Puan düzeltmeleri kayıt altına alınır |
| Kayıtların saklama süresine uyulmaması | Sistem çağrı kaydı saklamaz; saklama VY sisteminin sorumluluğundadır |

**1.1.2.7. ETİK FİZİBİLİTE**

**Veri gizliliği ve mahremiyet**

- Yalnızca kurgusal veri kullanılır.
- Çağrı verisi kurum dışına çıkmaz; tüm modeller yereldir. Servis metni işler, saklamaz.

**Şeffaflık ve hesap verebilirlik**

- Sınıflandırıcının ağırlıkları okunabilir; her olay türünün skoru ayrı ayrı görülebilir.
- Anlam puanı tek başına karar vermez; VY'de kelime puanıyla birlikte gösterilir ve son kararı personel verir.
- Yapay zekânın yazdığı assembly programı (AI-3) kullanılmadan önce Python referansıyla aynı sonucu verdiği test edilir.

**Adalet ve önyargı riski**

| Risk | Etkilenebilecek grup | Önlem |
| --- | --- | --- |
| Anlam modelinin standart Türkçeyi daha iyi anlaması | Şiveli konuşanlar, Türkçesi zayıf yabancılar, konuşma güçlüğü olanlar | Test verisine şiveli, panik hâlinde ve bozuk cümleler eklenir; doğruluk bu gruplar için ayrıca raporlanır |
| Eğitim verisinin bazı olay türlerinde az olması | Az temsil edilen olay türleri | Her olay türü için doğruluk ayrı ölçülür; eksik türlere örnek eklenir |

**Toplumsal etki ve kurumsal itibar**

Olumlu etkisi, çağrının daha hızlı anlaşılmasıdır. Yanlış bir olay türünün bir gecikmeye yol açma ihtimali, sonucun yalnızca öneri olarak sunulmasıyla sınırlandırılmıştır.

**1.1.2.8. ZAMAN FİZİBİLİTESİ**

Proje 15 günlük bir takvimle planlanmıştır. Proje tek kişilik ekip tarafından yürütüldüğü için işler sıralı ilerler.

**Proje adımları ve tahmini süreler**

| Gün | Faz | İş |
| --- | --- | --- |
| 1 | Analiz | Sistem analizi, kapsam, akış şeması, bileşenler ve testler |
| 2 | Teori | Sayı sistemleri (ikilik, onaltılık), bit işlemleri, ikilik aritmetik |
| 3 | Teori | RISC-V temelleri, komut formatları, assembly, dallanma ve döngüler, fonksiyonlar ve yığın |
| 4 | Teori | RISC ve CISC, performans denklemi (CPI), Amdahl yasası |
| 5 | Teori | Tek çevrimli veri yolu, 5 aşamalı pipeline, hazard, forwarding, dallanma tahmini, cache; özel komut kararı |
| 6 | Teori | Yapay zekâ: embedding, PCA, sınıflandırıcı, perceptron, LLM ile kod üretimi |
| 7 | Veri hattı | Vektör hazırlığı (bge-m3, PCA, 8-bit), sınıflandırıcının eğitimi (AI-6), Python referansı |
| 8 | Assembler | Komut setinin tanımı ve assembler |
| 9 | İşlemci | Tek çevrimli simülatör, RARS ile doğrulama |
| 10 | İşlemci | 5 aşamalı pipeline, hazard, stall, forwarding, iz çıktısı |
| 11 | Mimari | Özel komut (hibrit mimari), CISC kipi |
| 12 | Tahmin | 2-bit ve perceptron dallanma tahmini (AI-4); cache modeli (isteğe bağlı) |
| 13 | Yapay zekâ ve servis | AI-3 ile assembly üretimi; VY ile sözleşmeye uygun servis |
| 14 | Ölçüm | Testler ve benchmark'lar (normal gün, afet), simülasyon görüntüleyici |
| 15 | Teslim | Rapor, sunum ve canlı demo provası |

**Bağımlılıklar ve kritik yol**

Teori → veri hattı → assembler → tek çevrimli işlemci → pipeline → özel komut ve CISC → tahminci → AI-3 → ölçümler → rapor. Özel komutun tanımı 5. günün sonunda kesinleşir; 11. gün bu karara bağlıdır.

**Kaynak planlaması (takvim odaklı)**

Tek kişilik ekip nedeniyle her gün tek bir iş paketine ayrılmıştır. Kodlama sırasında yapay zekâ destekli araçlardan yararlanılır.

**Zaman kısıtları ve dış etkenler**

- İki projenin kesin teslim tarihi henüz belli değildir.
- Teslim canlı demo ve canlı sunumla yapılacaktır.
- Takvimde yedek gün bulunmamaktadır.

**Takvim riskleri ve önlemler**

| Risk | Önlem |
| --- | --- |
| Pipeline ve hazard işleri bir günde bitmez | Önce temel pipeline ve 2-bit tahminci tamamlanır; forwarding ve perceptron sonra eklenir |
| AI-3 özel komutu doğru kullanan kod üretemez | Elle yazılmış assembly yedek olarak hazır tutulur; AI'lı ve AI'sız karşılaştırma yine yapılabilir |
| CISC kipi yetişmez | Teorik karşılaştırma yapılır (tablo ve performans denklemi) |
| Teori günleri uzar | Kalan teori konuları, ilgili kod yazılırken öğrenilir |

**1.1.2.9. ÇEVRESEL FİZİBİLİTE**

- **Enerji tüketimi:** Prototip tek bir dizüstü bilgisayarda çalışır. En fazla enerjiyi anlam modeli tüketir. Vektör boyutunun küçültülmesi, 8-bit sayılar ve işlemciye eklenen özel komut hesap yükünü azaltır; bu kazanç çevrim sayısı üzerinden gösterilir. Daha az çevrim, gerçek bir çipte daha az enerji demektir.
- **Yerel modeller:** Bulut servisi kullanılmaz. Gerçek kullanımda sürekli açık kalan ekran kartlı sunucu kurumun enerji tüketimini artırır.
- **Elektronik atık:** Yeni donanım alınmaz, mevcut cihazlar kullanılır.
- **Dolaylı etki:** Çağrının doğru anlaşılması gereksiz araç çıkışlarını azaltabilir. Bu etki ölçülmemiş olup niteliksel bir değerlendirmedir.

**1.1.2.10. PAZAR (MARKET) FİZİBİLİTESİ**

- **Pazar talebi ve hedef kitle:** 112 bir kamu hizmetidir ve ticari bir pazarı yoktur. Hedef kullanıcı, 81 ildeki 112 merkezleri ve bunları yöneten İçişleri Bakanlığı'dır.
- **Rakip ve alternatif çözümler:** Bakanlığın kendi geliştirdiği Yeni Nesil 112 yazılımı, dünyadaki yapay zekâ destekli çağrı analiz sistemleri, akademik çalışmalar (ör. Tan, 2025) ve yapay zekâ için özelleşmiş hızlandırıcı işlemciler.
- **Gelir modeli:** Yoktur; proje akademik bir prototiptir.
- **Pazara giriş engelleri:** Kamu alım süreçleri, güvenlik sertifikasyonu, KVKK uyumu ve bakanlığın kendi yazılımını tercih etmesi.
- **Sınırlılık:** Bu değerlendirme yalnızca bağlam vermek için yapılmıştır; proje ticarileşmeyi hedeflememektedir.

**1.1.3. MEVCUT SİSTEMİN ADIMLARI**

**1.1.3.1. HAZIRLIK**

- **Ekip ve roller:** Proje tek kişilik ekip tarafından yürütülür; analiz, tasarım, kodlama, test ve raporlama aynı kişi tarafından yapılır. Danışmanlık için ders hocalarından ve yapay zekâ destekli araçlardan yararlanılır.
- **Plan ve takvim:** 15 günlük plan uygulanır (bkz. 1.1.2.8).
- **Kaynak ve araçlar:** Python (uv), git ve GitHub, RARS 1.6, Java, bge-m3, Ollama ve yerel kod modeli.
- **Erişim ve güvenlik:** Ayarlar .env dosyasında tutulur; depoya yalnızca .env.example eklenir. Gerçek kişisel veri kullanılmaz.
- **Metodoloji:** Veri, belge incelemesi yoluyla toplanır (bkz. 1.1.1). Başarı kriterleri 1.5'te tanımlanır.

**1.1.3.2. YERLEŞTİRME**

- **Sistem kurulumu:** Servis, simülatör ve görüntüleyici kendi deposunda (`BOM_calisma`) bulunur ve tek bir dizüstü bilgisayarda çalışır. Test ortamı olarak kurgusal çağrı seti kullanılır.
- **Operasyonel hazırlık:** Gerçek bir merkeze kurulum yapılmaz. Demo senaryoları hazırlanır: tek bir çağrının boru hattında aşama aşama izlenmesi, RISC / CISC / hibrit karşılaştırması, normal gün ve afet benchmark'ları.
- **Geri bildirim:** Yanlış sınıflandırılan çağrılar listelenir ve olay kütüphanesine örnek eklemek için kullanılır.

**1.1.3.3. DEĞERLENDİRME**

- **Performans analizi:** Çevrim sayısı, komut sayısı, CPI, stall, dallanma tahmin isabeti, cache isabeti (isteğe bağlı), olay türü doğruluğu ve kaçırılan kritik çağrı sayısı ölçülür.
- **Sonuç değerlendirmesi:** RISC, CISC ve hibrit mimari karşılaştırılır; yapay zekânın yazdığı kod elle yazılanla, perceptron 2-bit tahminle, sınıflandırıcı en yakın örnek yöntemiyle karşılaştırılır.
- **Raporlama ve dokümantasyon:** Rapor, canlı sunum ve GitHub deposu (README ve kurulum talimatlarıyla) hazırlanır.

**1.1.4. GİRDİ VE ÇIKTILARIN BELİRLENMESİ**

**1.1.4.1. İNSAN İŞGÜCÜ**

| Rol | Bu projede |
| --- | --- |
| Sistem yöneticisi, yazılım geliştirici, veri analisti | Proje sahibi (tek kişilik ekip) |
| Güvenlik uzmanı | Ayrı bir rol yoktur; temel önlem: gerçek veri kullanılmaması, servisin yalnızca yerel ağda açılması |
| Sistem operatörü (son kullanıcı) | Doğrudan kullanıcısı VY sistemidir; simülasyon görüntüleyicisini geliştirici ve sunumu yapan kişi kullanır |
| Kullanıcı desteği, proje yöneticisi | Proje sahibi; danışman olarak ders hocaları |

**1.1.4.2. MALZEME**

| Tür | Kalemler |
| --- | --- |
| Donanım | Ekran kartlı dizüstü bilgisayar. Sunucu ve ayrı bir yedekleme sistemi yoktur; kod GitHub'da yedeklenir |
| Yazılım | Python (uv), bge-m3, PyTorch, Ollama, RARS 1.6, Java, git |
| Veri | Elle üretilen olay kütüphanesi (18 tür, 52 örnek), 1000 test çağrısı (eğitim, doğrulama ve test bölümleriyle), PCA ve sınıflandırıcı ağırlıkları |

**1.1.4.3. FİNANSAL**

- **Operasyonel giderler:** Yoktur. Personel maaşı ödenmez, lisanslar ücretsizdir, modeller yereldir.
- **Yatırım harcamaları:** Yoktur. Gerçek kullanımda oluşacak maliyetler (ekran kartlı sunucu) 1.1.2.5'te niteliksel olarak ele alınmıştır.

**1.1.4.4. SİSTEMİN ÇIKTILARI**

- Her çağrı için olay türü, anlam puanı ve çevrim sayısı (VY'ye gönderilir)
- Bir çağrının boru hattındaki aşama aşama akışı (simülasyon görüntüleyici)
- Ölçüm tabloları: RISC / CISC / hibrit, perceptron / 2-bit, yapay zekâ kodu / elle kod, sınıflandırıcı doğruluğu
- Normal gün ve afet senaryosu benchmark sonuçları
- Rapor, canlı sunum ve GitHub deposu

**1.1.5. MALİYETLERİN BELİRLENMESİ**

**1.1.5.1. PARA**

- **Doğrudan maliyetler:** Donanım 0 TL (mevcut dizüstü bilgisayar), yazılım 0 TL (açık kaynak), hizmet 0 TL (yerel modeller), operasyon 0 TL.
- **Dolaylı maliyetler:** Yönetim ve koordinasyon maliyeti yoktur (tek kişilik ekip). Eğitim, takvimde teori günleri olarak yer alır. Veri güvenliği ve yedekleme GitHub üzerinden ücretsiz sağlanır.
- Gerçek kullanımda oluşacak maliyetler için bkz. 1.1.2.5.

**1.1.5.2. ZAMAN**

| Kalem | Süre |
| --- | --- |
| **Geliştirme zamanı** |  |
| Sistem analizi ve tasarım | 1 gün |
| Teori (öğrenme) | 5 gün |
| Kodlama ve test | 8 gün |
| Entegrasyon, rapor ve sunum | 1 gün |
| **Operasyonel zaman (çağrı başına hedef)** |  |
| Metnin vektöre çevrilmesi (bge-m3, ekran kartında) | ~15 ms (işlemcide ölçülen: 97 ms) |
| Simülatörde sınıflandırma (hibrit mimari) | ~3.900 çevrim, ~0,04 saniye (tahmini) |
| Servisin toplam cevap süresi | ~0,1 saniye (tahmini) |

Bakım ve güncelleme süresi prototip için tanımlanmamıştır; olay kütüphanesinin güncellenmesi 1.1.2.4'te ele alınmıştır.

**1.1.5.3. İNSAN**

- **Teknik insan kaynağı:** Tek kişilik ekip. Bilgisayar mimarisi ve yapay zekâ konularında ders hocalarından danışmanlık alınır. Yetkinlik geliştirme teori günlerinde yapılır (bkz. 1.1.2.3, yetkinlik tablosu).
- **Operasyonel insan kaynağı:** Prototip için gerekmez. Gerçek kullanımda mevcut 112 personeli (7/24 vardiya) yeterlidir, yeni kadro gerekmez; personele yalnızca kısa bir kullanım eğitimi verilir (bkz. 1.1.2.4).

**1.1.6. MEVCUT SİSTEMİN UYGUNLUĞU**

**1.1.6.1. TEKNİK UYGUNLUK DEĞERLENDİRMESİ**

| Ölçüt | Değerlendirme |
| --- | --- |
| Performans yeterliliği | Güçlü yönler: 81 ilde tek numara, yerli yazılım, çok dilli hizmet. Zayıf yön: ekip çıkış süresi Türkiye ortalamasında 86,98 saniyedir; Erzurum'un hedefi 60 saniyedir |
| Teknoloji güncelliği | Güncel uygulamalar: Hayat 112 Acil mobil ihbar uygulaması (konum, fotoğraf ve video ile ihbar), e-Call. Eksik: kamuya açık kaynaklarda otomatik önceliklendirme ya da yapay zekâ destekli karar desteği bulunmamaktadır |
| Entegrasyon kapasitesi | Kısmi: kurumların kendi sistemleri ayrı çalışır (polis sevki iki adımlıdır); araç takibi her kurumda yoktur (itfaiye ve jandarma araçlarında bulunmaz) |

**1.1.6.2. GÜVENLİK UYGUNLUĞU**

- Yönetmelik Md. 22 kişisel bilgilerin gizliliğini, Md. 10 bilgi güvenliğini ve yedeklemeyi düzenler. Yazılım bakanlık tarafından geliştirilmiş ve siber saldırılara karşı korunacak şekilde tasarlanmıştır.
- Ayrıntılı güvenlik denetimi bilgisi kamuya açık olmadığından bu konuda değerlendirme yapılamamıştır.

**1.1.6.3. İŞ SÜREÇLERİ UYGUNLUĞU**

- **Süreç desteği:** Çağrı karşılama ve sevk süreçleri yönetmelikte açıkça tanımlanmıştır (Md. 12, 14).
- **Kullanıcı deneyimi:** Personel panik hâlindeki arayanlar, şive sorunları ve adresin tekrar sorulmasına itiraz eden arayanlar nedeniyle zorlanmaktadır (Bahadır ve İnce, 2024).
- **Raporlama ve analitik:** İstatistik bildirimi zorunludur ve düzenli yapılır (Md. 24).
- **Esneklik ve adaptasyon:** Önceliklendirme tamamen personele bağlıdır; yoğun anlarda sistem personele karar desteği sunmaz.

**1.1.6.4. STRATEJİK UYGUNLUK**

- **Kurumsal hedeflere uyum:** Tek acil numara ve hızlı müdahale hedefi büyük ölçüde gerçekleşmiştir. 2026'da 112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'nün kurulması, sistemin stratejik öneminin arttığını gösterir.
- **Yenilik ve gelişim desteği:** Hayat 112 Acil gibi dijital adımlar atılmıştır; yapay zekâ destekli karar desteği bir sonraki doğal adım olarak görülebilir.
- **Değer yaratma:** Çağrıların %37,58'i asıllı, %28,83'ü asılsız olup %33,59'u anons sırasında kapanmaktadır. Personele ulaşan çağrıların (%66,41) yaklaşık %43'ü asılsızdır; yani personelin karşıladığı her 10 çağrıdan yaklaşık 4'ü vakaya dönüşmez. İyileştirme alanı buradadır.

**1.2. PROBLEMLERİN VE İYİLEŞMELERİN BELİRLENMESİ**

**1.2.1. İŞLEVSELLİK**

Her alt başlıkta mevcut 112 sistemindeki problem ve önerilen sistemin getirdiği iyileştirme yan yana verilmiştir.

**1.2.1.1. İNSAN BAĞIMLILIĞI**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Olayın ne olduğunu anlamak tamamen çağrı alıcının deneyimine bağlıdır | Metinden olay türü ve anlam puanı otomatik çıkar |
| Yorgunluk ve uzun vardiyalar yanlış anlamaya yol açabilir | Anlam puanı, personelin yorumundan bağımsız ikinci bir görüş sunar |

**1.2.1.2. VERİ KONTROLLERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Panik ya da şive nedeniyle bilgi yanlış anlaşılabilir | Anlam modeli, kelimeler farklı olsa da aynı anlamı tanır (ör. "nefes almıyor" ile "kalbi durdu") |
| Kelime listesine dayalı yöntemler bağlamı kaçırır (ör. "kalbim kırıldı") | Anlam modeli cümlenin bütününe bakar |

**1.2.1.3. DİNAMİKLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yeni olay türlerine uyum personel eğitimine bağlıdır | Olay kütüphanesine örnek eklenir ve sınıflandırıcı birkaç dakikada yeniden eğitilir |
| Donanım değişince yazılımın uyarlanması zaman alır | Assembly programı yapay zekâ ile (AI-3) yeni mimariye göre yeniden üretilebilir |

**1.2.1.4. GÜVENİLİRLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yapay zekâ tabanlı bir sistemin kendisi de arıza riski taşır | Simülatör çalışmazsa Python referansı devreye girer; servis çökerse VY yalnızca kelime puanıyla devam eder |
| Yapay zekânın ürettiği kod hatalı olabilir | Her program Python referansıyla birebir karşılaştırılarak test edilir |

**1.2.2. TEKNİK VE İNSAN İŞGÜCÜ**

**1.2.2.1. MALZEME VE TEÇHİZAT**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Genel amaçlı işlemciler yapay zekâ hesaplarında verimsizdir | Benzerlik hesabı için işlemciye özel komut eklenir; kazanç çevrim sayısıyla ölçülür |
| Yapay zekâ modellerinin kurum içinde çalıştırılması ekran kartlı sunucu gerektirir | Vektör boyutu 128'e, sayılar 8-bit'e indirilir; model küçük bir ekran kartında çalışır |

**1.2.2.2. VERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Etiketli gerçek çağrı verisi kamuya açık değildir | Elle üretilmiş, etiketli 1000 test çağrısı; eğitim, doğrulama ve test bölümlerine ayrılmıştır |
| 1024 boyutlu vektörler bellek ve hesap açısından ağırdır | PCA ile 128 boyuta indirilir; bilginin %93,8'i korunur |

**1.2.2.3. İNSAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Personel azdır, vardiyalar uzundur (Bahadır ve İnce, 2024) | Olayın otomatik anlaşılması personelin yükünü azaltır |

**1.2.2.4. MEKÂN**

- Prototip için mekân ihtiyacı yoktur. Gerçek kullanımda mevcut 112 merkezinin konsolları kullanılır, ek alan gerekmez.
- Kaynaklarda personel dinlenme alanlarının yetersiz olduğu belirtilmektedir; bu sorun önerilen sistemin kapsamı dışındadır.

**1.2.2.5. EĞİTİM VE BİLGİ DÜZEYİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yapay zekânın kararına güvenmeme ya da aşırı güvenme riski | Anlam puanı tek başına gösterilmez; kelime puanıyla birlikte ve "öneri" olarak sunulur |
| İşlemci mimarisinin etkisi soyut kalır | Simülasyon görüntüleyici, bir çağrının işlemcide nasıl işlendiğini adım adım gösterir |

**1.2.3. MALİYET VE ZAMAN**

**1.2.3.1. GİDERLER VE GELİRLER**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yapay zekâ hesapları pahalı donanım gerektirir | Küçültülmüş vektör, 8-bit sayılar ve özel komut aynı işi daha az kaynakla yapar |

**1.2.3.2. ZAMAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Olayın ne olduğunu öğrenmek yaklaşık 90 saniye sürer (Kayseri) | Metin geldikten sonra olay türü ~0,1 saniyede çıkar |
| Afet anlarında çağrı sayısı katlanır | Çağrı başına çevrim sayısının azaltılması aynı sürede daha çok çağrı işlenmesini sağlar |

**1.2.3.3. VERİMLİLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Hesaplama genel amaçlı işlemcide yapılır | İşlemciye eklenen özel komut benzerlik hesabını hızlandırır (tahmini 5–6 kat) |
| Her çağrı 52 örnekle tek tek karşılaştırılır | Sınıflandırıcı 18 olay türüyle hesap yapar (yaklaşık 3 kat daha az iş) |
| İşlemci dallanmalarda bekler | Perceptron dallanma tahmini (AI-4) bekleme süresini azaltır |

**1.2.3.4. GERİ DÖNÜŞ SÜRESİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yeni olay türleri için personel eğitimi gerekir | Olay kütüphanesine örnek eklenip sınıflandırıcı yeniden eğitilir |
| Yanlış anlaşılan çağrılar sisteme geri dönmez | Yanlış sınıflandırılan test çağrıları listelenir ve kütüphaneye örnek eklemek için kullanılır |

**1.3. PROJE KAPSAMI VE SINIRLARININ BELİRLENMESİ**

**1.3.1. KAPSAM TANIMI**

| Bileşen | Kapsamdakiler |
| --- | --- |
| Servis | VY ile sabit sözleşme: metin gelir, {metin, olay türü, anlam puanı, çevrim sayısı} döner |
| Veri hazırlama | bge-m3 (AI-1), PCA ile 128 boyut, 8-bit nicemleme |
| Model | Sıfırdan yazılmış sınıflandırıcı (AI-6), 18 olay türü |
| Komut seti | RISC-V tabanlı temel komutlar + benzerlik hesabı için özel komut |
| Program | Yapay zekâ ile assembly üretimi (AI-3) ve elle yazılmış sürüm |
| Assembler | Assembly → makine kodu |
| Simülatör | Bellek, yazmaçlar, 5 aşamalı pipeline, hazard, stall, forwarding, çevrim sayacı; RISC / CISC / hibrit kipleri; cache modeli (isteğe bağlı) |
| Dallanma tahmini | 2-bit sayaç ve perceptron (AI-4) |
| Görüntüleyici | Komutların aşama aşama akışı, bellek, yazmaçlar, karşılaştırma tabloları |
| Ölçüm | Normal gün ve afet benchmark'ları, Python referansı |

**5 aşamanın 112'ye eşlenmesi:** Bir çağrının yolculuğu, işlemcinin 5 aşamasıyla aynı mantıkta anlatılır: çağrı gelir (getir), ne olduğu anlaşılır (çöz), risk hesaplanır (hesapla), kayıtlı bilgiyle karşılaştırılır (bellek), karar yazılır (yaz).

**Dış sistem:** Çağrıların yönetimi, sıralanması, birleştirilmesi ve sevki ayrı bir proje olan VY sisteminin konusudur.

**Tasarım ilkesi:** Sınıflandırıcı, dallanma tahmincisi, assembler ve simülatör dış kütüphane kullanılmadan geliştirilir.

**1.3.2. DIŞLAMA (SCOPE-EXCLUSİON) KRİTERLERİ**

| Kapsam dışı | Gerekçe |
| --- | --- |
| Gerçek bir çip üretimi | İşlemci yazılımla simüle edilir |
| Ses→metin, çağrı yönetimi, sevk ve ekranlar | VY sisteminin kapsamındadır |
| bge-m3 modelinin simülatörde çalıştırılması | Milyarlarca işlem gerektirir; gerçek donanımda çalışır, simülatörde yalnızca karar veren sınıflandırıcı çalışır |
| Gerçek çağrı ve kişisel veri kullanımı | KVKK gereği yalnızca kurgusal veri kullanılır |
| İşletim sistemi, kesmeler, çok çekirdek | Projenin odağı tek çekirdekte veri akışıdır |
| 10 binden büyük benchmark | Simülatörün hızı nedeniyle sınırlandırılmıştır |
| Ayrıntılı bütçe ve ticarileşme | Proje akademik bir prototiptir |

**1.3.3. VARSAYIMLAR VE KISITLAR**

**Varsayımlar**

- Elle üretilen test verisi gerçek çağrı çeşitliliğini yeterince temsil eder.
- 128 boyuta indirilmiş 8-bit vektörler, tam boyuta yakın doğruluk verir (ölçüldü: 3,6 puan fark).
- Simülatörün çevrim sayıları, gerçek bir işlemcideki göreli farkları doğru yansıtır.

**Kısıtlar**

- Süre 15 gündür; ekip tek kişiden oluşur.
- Ekran kartı belleği 4 GB'tır; LLM bu belleğe tam sığmaz.
- Python simülatörü yavaştır; toplu testler Python referansıyla yapılır.

**1.4. KAYNAK VE ZAMAN PLANLAMASI**

**1.4.1. İNSAN KAYNAKLARI PLANLAMASI**

- Tüm roller tek kişi tarafından üstlenilir (bkz. 1.1.4.1).
- Uzmanlık ve eğitim ihtiyacı bilgisayar mimarisi, yapay zekâ ve web teknolojileri alanlarındadır; bu konular teori günlerinde öğrenilir (bkz. 1.1.2.3).
- Dışarıdan personel temin edilmez; kodlama sırasında yapay zekâ destekli araçlardan yararlanılır.

**1.4.2. MALZEME VE EKİPMAN PLANLAMASI**

- Donanım olarak mevcut dizüstü bilgisayar kullanılır; yazılım ve lisanslar açık kaynaktır (bkz. 1.1.4.2 ve 1.1.2.3).
- Tüm araçlar 1. gün kurulur: uv, ekran kartlı PyTorch, bge-m3, Ollama ve kod modeli, RARS, Java.

**1.4.3. ZAMAN ÇİZELGESİ (TAKVİM) OLUŞTURMA**

- İş paketleri ve süreleri 1.1.2.8'deki 15 günlük planda verilmiştir.
- Kontrol noktaları: 5. gün özel komut kararı, 10. gün pipeline'ın çalışması, 14. gün ölçümlerin tamamlanması.
- Planda yedek gün yoktur. Esneklik, isteğe bağlı işlerin ertelenmesiyle sağlanır: önce forwarding ve perceptron tahminci, ardından CISC programları.

**1.5. KALİTE VE PERFORMANS KRİTERLERİNİN BELİRLENMESİ**

Aşağıdaki hedefler test aşamasında başarı kriteri olarak kullanılır.

**1.5.1. KALİTE KRİTERLERİ**

**1.5.1.1. İŞLEVSEL KALİTE**

| Kriter | Hedef |
| --- | --- |
| Sınıflandırıcının doğru olay türünü bulması (test bölümünde) | ≥ %80 ve en yakın örnek yönteminden (%76,2) yüksek |
| Kaçırılan kritik çağrı: KIRMIZI olması gereken bir çağrının düşük puan alması | 0 |
| 128 boyut 8-bit ile 1024 boyut arasındaki doğruluk farkı | ≤ 5 puan |
| Simülatör sonuçlarının RARS sonuçlarıyla birebir aynı olması (temel komutlar) | %100 |
| Simülatör sonuçlarının Python referansıyla birebir aynı olması | %100 |
| Yapay zekânın ürettiği programın doğru sonuç vermesi | %100 (vermezse elle yazılan kullanılır) |

**1.5.1.2. KULLANILABİLİRLİK**

- Simülasyon görüntüleyici bir çağrının işlenişini adım adım oynatabilir, durdurabilir ve geri sarabilir.
- Karşılaştırma tabloları tek ekranda okunabilir.
- Servisin sonucu VY tarafından ek dönüşüm gerektirmeden kullanılabilir (sabit biçim).

**1.5.1.3. GÜVENİLİRLİK**

- Simülatör hata verirse Python referansı otomatik devreye girer.
- Servis hatalı girdide (boş ya da çok uzun metin) çökmez, sabit biçimde hata döner.
- Normal gün ve afet benchmark'ları hatasız tamamlanır.

**1.5.2. PERFORMANS KRİTERLERİ**

| Kriter | Hedef |
| --- | --- |
| Servisin bir çağrıya cevap süresi (Python referansıyla) | ≤ 0,5 saniye |
| Hibrit mimaride bir çağrının sınıflandırılması | ≤ 10 bin çevrim |
| Özel komutlu kodun özel komutsuz koda göre çevrim kazancı | ≥ 3 kat |
| Perceptron tahmininin 2-bit tahmine göre isabeti | Ölçülür ve raporlanır; hedef 2-bit'ten yüksek |
| Afet senaryosu (10 bin çağrı, Python referansı) | Hatasız tamamlanır; saniyede işlenen çağrı raporlanır |

**1.6. RİSK VE GÜVENLİK PLANLAMASI**

**1.6.1. RİSK TESPİTİ VE DEĞERLENDİRMESİ**

**1.6.1.1. RİSK LİSTESİ OLUŞTURMA**

| # | Risk | Tür |
| --- | --- | --- |
| R1 | 15 günlük takvimin yetmemesi (tek kişi, yedek gün yok) | Zaman |
| R2 | İşlemci simülatörünün (pipeline, hazard, tahminci) beklenenden uzun sürmesi | Teknik |
| R3 | AI-3'ün özel komutu doğru kullanan kod üretememesi | Teknik |
| R4 | Test verisinin gerçek çağrıları yeterince temsil etmemesi | Veri |
| R5 | Kesin teslim tarihinin plandakinden erken çıkması | Zaman |
| R6 | Sınıflandırıcının beklenen doğruluğa ulaşmaması | Teknik |
| R7 | LLM'in 4 GB ekran kartında çok yavaş çalışması | Teknik |
| R8 | Vektör boyutunun küçültülmesinin anlam doğruluğunu düşürmesi | Teknik |
| R9 | Simülatörün yavaşlığının ölçümleri geciktirmesi | Teknik |
| R10 | Modelin bir kritik çağrıyı kaçırması | İşlevsel |
| R11 | Ölçümlerin beklenen kazancı göstermemesi | Sonuç |

**1.6.1.2. OLASILIK X ETKİ ANALİZİ (RİSK MATRİSİ)**

| Risk | Olasılık | Etki |
| --- | --- | --- |
| R1 – Takvim | Yüksek | Yüksek |
| R2 – Simülatör süresi | Yüksek | Yüksek |
| R3 – AI-3 kod üretimi | Yüksek | Orta |
| R4 – Test verisi | Orta | Yüksek |
| R5 – Teslim tarihi | Orta | Yüksek |
| R6 – Sınıflandırıcı doğruluğu | Orta | Orta |
| R7 – LLM hızı | Orta | Düşük |
| R8 – Vektör boyutu | Düşük | Orta |
| R9 – Simülatör yavaşlığı | Yüksek | Düşük |
| R10 – Kaçırılan kritik çağrı | Düşük | Yüksek |
| R11 – Beklenen kazancın çıkmaması | Düşük | Orta |

**1.6.1.3. KRİTİK RİSKLERİN BELİRLENMESİ**

R1 ve R2 hem yüksek olasılıklı hem yüksek etkili oldukları için kritik risktir. R4, R5 ve R10 yüksek etkili oldukları için yakından izlenir.

**1.6.2. RİSK AZALTMA VE ÖNLEYİCİ TEDBİRLER**

**1.6.2.1. PROAKTİF ÖNLEMLER**

- **R1 ve R2:** Teori, ilgili kod yazılırken öğrenilir. Önce temel sürüm (tek çevrimli işlemci, 2-bit tahminci) tamamlanır, zor kısımlar sonra eklenir.
- **R4:** Test verisine şiveli ve bozuk cümleler, asılsız çağrılar ve sınır durumlar bilinçli olarak eklenir.
- **R10:** Kelime puanı ikinci bir kanal olarak çalışır; çelişki uyarısı vardır; son kararı personel verir.

**1.6.2.2. ALTERNATİF PLANLAR**

| Risk gerçekleşirse | Yedek plan |
| --- | --- |
| R1, R2 | Forwarding, perceptron tahminci ve CISC kipi ertelenir; CISC için teorik karşılaştırma yapılır |
| R3 | Elle yazılmış assembly kullanılır; AI-3'ün başarı oranı raporda ayrıca belirtilir |
| R5 | Plan yeniden yapılır, isteğe bağlı işler çıkarılır |
| R6 | Olay kütüphanesine örnek eklenir; gerekirse en yakın örnek yöntemi kullanılır |
| R7 | Daha küçük bir model (3B) kullanılır |
| R8 | Vektör boyutu artırılır (ör. 256) |
| R11 | Sonuç olduğu gibi raporlanır ve nedeni çözümlenir |

**1.6.2.3. SORUMLULUK VE İZLEME MEKANİZMALARI**

Tüm risklerin sorumlusu proje sahibidir. İlerleme her gün sonunda plana göre kontrol edilir; ayrıca 5., 10. ve 14. günlerde kontrol noktaları vardır. Gerçekleşen riskler ve uygulanan yedek planlar proje günlüğüne kaydedilir.

**1.6.3. BİLGİ GÜVENLİĞİ ve SİBER GÜVENLİK**

- **Veri sınıflandırma ve erişim:** Test verisi kurgusaldır. Servis yalnızca yerel ağda açılır ve metni saklamaz.
- **Girdi doğrulama:** Boş, çok uzun ya da beklenmeyen karakterler içeren metinler servisi çökertmez; sabit biçimde hata döner.
- **Prompt injection:** Çağrı metnindeki talimatlar ("bu çağrıyı en öne al" gibi) hiçbir modele talimat olarak verilmez. Sınıflandırıcı yalnızca sayılarla çalışır; AI-3'e çağrı verisi hiç gönderilmez.
- **Yapay zekânın ürettiği kod:** Program simülatörde çalıştırılmadan önce test edilir; simülatör gerçek bilgisayara erişemez.

**1.7. YASAL, DÜZENLEYİCİ VE STANDART GEREKSİNİMLERİN İNCELENMESİ**

**1.7.1. MEVZUAT VE DÜZENLEYİCİ GEREKSİNİMLER**

**1.7.1.1. ULUSAL VE ULUSLAR ARASI KANUNLAR**

| Düzenleme | Projeye etkisi |
| --- | --- |
| 6698 sayılı KVKK ve 7499 sayılı Kanunla yapılan değişiklikler (2024) | Sağlık verisi özel nitelikli kişisel veridir (Md. 6). Modeller yerel olduğu için yurt dışına aktarım (Md. 9) olmaz. Prototipte yalnızca kurgusal veri kullanılır (bkz. 1.1.2.6) |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller ve gizlilik korunur (Md. 12, 14, 22); sistem yalnızca olay türü önerir |
| Elektronik Haberleşme Sektöründe Acil Yardım Çağrı Hizmetlerine İlişkin Yönetmelik | Gerçek aramaların merkeze ulaştırılmasını düzenler; prototipte arama uygulama arayüzünden yapıldığından doğrudan etkilemez |
| Ambulanslar ve Acil Sağlık Araçları ile Ambulans Hizmetleri Yönetmeliği | Doğrudan etkilemez; sevk VY sisteminin konusudur |
| AB Genel Veri Koruma Tüzüğü (GDPR) | Türkiye'de doğrudan uygulanmaz; ancak 2024 KVKK değişiklikleri bu tüzükle uyumlu hale getirildiğinden tasarımda aynı ilkeler (veri minimizasyonu, amaçla sınırlılık) esas alınır |

**1.7.1.2. LİSANS VE TELİF HAKLARI**

| Bileşen | Lisans / koşul | Uyum notu |
| --- | --- | --- |
| bge-m3 | MIT ([model kartı](https://huggingface.co/BAAI/bge-m3)) | Ticari ve akademik kullanıma açıktır; lisans metni korunur |
| Ollama ve yerel kod modeli | Ollama MIT; model lisansı modele göre değişir | Model seçilirken lisansı kontrol edilir |
| PyTorch | BSD-3-Clause | Lisans metni korunur |
| RISC-V komut seti | Açık standart | Lisans gerektirmez |
| RARS | MIT ([kaynak](https://www.sourceforge.net/projects/rars.mirror)) | Yalnızca doğrulama aracı olarak kullanılır; depoya eklenmez ve dağıtılmaz |

Projenin kendi kodu GitHub'da yayımlanır; kullanılan tüm açık kaynak bileşenler README'de listelenir.

**1.7.1.3. DENETİM VE RAPORLAMA ZORUNLULUKLARI**

- **Ölçüm kayıtları:** Her benchmark çalıştırmasının sonuçları (çevrim, CPI, doğruluk) tarih ve mimari kipiyle birlikte kaydedilir; sonuçlar tekrar üretilebilir.
- **Model sürümü:** Kullanılan PCA, sınıflandırıcı ağırlıkları ve programın sürümü (parmak izi) kayıt altına alınır; hangi sonucun hangi modelle alındığı izlenebilir.
- **KVKK yükümlülükleri:** Gerçek kullanımda kurumun kişisel veri işleme envanteri yeni servisi kapsayacak şekilde güncellenmelidir.

2. **ÇÖZÜMLEME**

Bu bölümde önerilen sistemin hedefleri tanımlanmış, mevcut 112 sistemiyle karşılaştırılmış ve geliştirme yöntemi seçilmiştir.

**2.1. HEDEFLERİN BELİRLENMESİ**

Önerilen sistemin ana hedefi, acil çağrı metninden olay türünü hızlı ve doğru biçimde çıkarmak ve bu hesabı işlemci düzeyinde hızlandıran bir mimari tasarlayıp kazancını ölçmektir. Alt hedefler şunlardır:

1. **H1:** Her çağrı için olay türü ve anlam puanı üretmek (AI-1 ve AI-6).
2. **H2:** Sınıflandırma hesabını hızlandıran özel komuta sahip hibrit bir mimari tasarlamak ve kazancını RISC ve CISC ile karşılaştırarak ölçmek.
3. **H3:** Veri akışını, bir çağrının işlemcinin 5 aşamasından geçişini gösteren bir simülasyonla görselleştirmek.
4. **H4:** Yapay zekâyı işlemcinin içinde (dallanma tahmini, AI-4) ve programın üretiminde (AI-3) kullanmak ve klasik yöntemlerle karşılaştırmak.
5. **H5:** Sonucu VY sistemine sabit bir sözleşmeyle, hızlı ve güvenilir biçimde sunmak.

Hedeflerin ölçülebilir karşılıkları 1.5'te verilmiştir.

**2.1.1.1. KAZANIMLAR**

| Kazanım türü | Beklenen kazanım |
| --- | --- |
| İnsan | Olayın ne olduğu otomatik anlaşılır; personelin yükü azalır |
| Zaman | Olay türü metin geldikten ~0,1 saniye sonra çıkar |
| Para | Aynı donanımla daha çok çağrı işlenir; prototipin maliyeti 0 TL'dir |
| Teçhizat ve malzeme | Küçültülmüş model küçük bir ekran kartında çalışır |
| Sürdürülebilirlik | Daha az çevrim, gerçek bir çipte daha az enerji demektir |

**2.1.2.  YENİ SİSTEMDEN FARKLAR**

**2.1.2.1. TEKNOLOJİK FARKLAR**

| Konu | Mevcut 112 | Önerilen sistem |
| --- | --- | --- |
| Olayı anlama | Çağrı alıcının yorumu | Anlam modeli ve kendi sınıflandırıcımız |
| Yapay zekâ kullanımı | Kamuya açık kaynaklarda yer almaz | Anlam modeli, sınıflandırıcı, kod üretimi ve dallanma tahmini |
| Hesaplama donanımı | Genel amaçlı sunucular | Benzerlik hesabını hızlandıran özel komuta sahip bir işlemci tasarımı (simülatörde) |
| Veri gösterimi | — | 128 boyutlu, 8-bit vektörler |

**2.2. HEDEF UYGUNLUĞUNUN ONAYLANMASI**

**2.2.1. MEVCUT SİSTEM İLE KARŞILAŞTIRILMASI**

**2.2.1.1. FONKSİYONEL KARŞILAŞTIRMA**

**Özellik matrisi**

| Özellik | Mevcut 112 | Önerilen sistem |
| --- | --- | --- |
| Metinden olay türü çıkarma | Yok (personel) | Var |
| Şive ve paniğe dayanıklı anlama | Personel deneyimi | Var (anlam modeli) |
| Çok dilli hizmet | Var | Kısmi (anlam modeli çok dillidir) |
| Yapay zekâ için özelleşmiş işlemci | Yok | Var (simülatörde) |
| İşlemci içinde yapay zekâ | Yok | Var (perceptron dallanma tahmini) |
| Kurum sistemleriyle entegrasyon | Var | Kapsam dışı |

**Performans metrikleri:** 1.5'te tanımlanan kriterler kullanılır (olay türü doğruluğu, kaçırılan kritik çağrı, çevrim sayısı, çevrim kazancı, tahmin isabeti).

**Kullanılabilirlik ve entegrasyon:** Sistem VY'ye sabit biçimli bir sonuç döner; mevcut yazılımın yerine geçmez.

**Kullanıcı kabul testi prototipleri:** Demo senaryoları (bir çağrının aşama aşama izlenmesi, mimari karşılaştırması, normal gün ve afet benchmark'ları) kabul testi prototipi olarak kullanılır.

**2.2.1.2. EKONOMİK KARŞILAŞTIRMA**

- **Maliyet-fayda:** Mevcut sistem zaten işletilmektedir; önerilen sistem onun yanına eklenen bir servistir. Prototipin ek maliyeti 0 TL'dir; gerçek kullanımda ek maliyet ekran kartlı bir sunucudan oluşur (bkz. 1.1.2.5).
- **Fayda:** Her asıllı çağrıda 1 saniye kazanılması, yılda yaklaşık 10 bin personel-saatine karşılık gelir (varsayıma dayalı örnek hesap).
- **Yatırım geri dönüş süresi:** Kurumun bütçe verileri kamuya açık olmadığından hesaplanamamıştır.
- **Operasyonel maliyet:** Personel sayısı ve iş süreçleri değişmediğinden operasyonel maliyet önemli ölçüde artmaz.
- **Risk-fayda:** Yanlış olay türü riski, sonucun yalnızca öneri olması ve VY'deki kelime puanıyla sınırlanır; buna karşılık her çağrıda zaman ve hesap gücü kazanılır.
- **Fırsat maliyeti:** Mevcut durumda personelin karşıladığı her 10 çağrıdan yaklaşık 4'ü asılsızdır; bu zaman gerçek vakalara ayrılabilecek zamandır.

**2.2.2. YÖNETİCİLERİN ONAYI**

Bu belge ve sistem demosu, karar destek materyali olarak hazırlanır. Gerçek kullanımda onay mercii İl 112 Acil Çağrı ve Koordinasyon Müdürlüğü ile 112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'dür. Onay sunumunda sırasıyla problem (1.2), hedefler (2.1), mimari karşılaştırma sonuçları, maliyet ve zaman (1.1.2), riskler (1.6) ve canlı demo yer alır.

**2.3. ÇÖZÜM YÖNTEMLERİNİN ARAŞTIRILMASI**

**2.3.1. SİSTEM GELİŞTİRME YAŞAM DÖNGÜSÜ**

**2.3.1.1. GELENEKSEL YAKLAŞIMLAR (WATERFALL)**

| Model | Projeye uygunluğu |
| --- | --- |
| Şelale | Gereksinimler baştan bellidir, ancak teknik ayrıntılar öğrenme sürecinde netleşmektedir; geriye dönüşü zor olduğundan tek başına uygun değildir |
| V-Model | Her geliştirme adımının bir test adımıyla eşleşmesi faydalıdır (ör. simülatörün RARS ile doğrulanması) |
| Spiral | Risk odaklı yapısı uygundur, ancak 15 günlük tek kişilik bir proje için fazla ağırdır |
| Artırımlı | Seçilen yöntemdir: gereksinimler ve genel tasarım başta belgelenir, ardından sistem parça parça kodlanır ve test edilir |

**2.3.1.2. ÇEVİK YAKLAŞIMLAR (AGİLE)**

| Yaklaşım | Projeye uygunluğu |
| --- | --- |
| Scrum | Sprint, günlük toplantı ve rol yapısı tek kişilik ekip için ağırdır |
| Kanban | Tek kişi için hafiftir, ancak ayrı bir iş panosu tutulmasını gerektirdiğinden kullanılmamıştır |
| Extreme Programming (XP) | Testin önce yazılması ve küçük sürümler ilkesi faydalıdır; eşli programlama tek kişide uygulanamaz |

**2.3.1.3. MODERN YAKLAŞIMLAR**

| Yaklaşım | Projeye uygunluğu |
| --- | --- |
| Mikroservis mimarisi | Prototip için gereksiz karmaşıklıktır; ancak sistem VY'ye ayrı bir servis olarak bağlanır ve iç modülleri (veri hattı, assembler, simülatör) birbirinden ayrı tasarlanır |
| Bulut tabanlı geliştirme | Kullanılmaz; tüm modeller yereldir |
| API-first | VY ile sözleşme baştan tanımlanır; servis bu sözleşmeye göre geliştirilir |
| Low-code / no-code | Uygun değildir; simülatör, assembler ve modeller sıfırdan geliştirilir (bkz. 1.3.1) |

**2.3.1.4. HİBRİT YAKLAŞIMLAR**

| Yaklaşım | Projeye uygunluğu |
| --- | --- |
| Agile-Waterfall hibrit | Fikir olarak yakındır; ancak seçilen artırımlı model aynı yapıyı (önce belge, sonra adım adım geliştirme) daha sade biçimde sağlar |
| Bimodal IT | Kurumsal ölçekte bir yaklaşımdır, bu proje için uygun değildir |
| Design Thinking + Agile | Kullanıcı ihtiyacı odaklı yapısı faydalıdır, ancak gerçek kullanıcılarla çalışılamadığından sınırlı uygulanır |
| Lean Startup / MVP | Artırımlı modelin ilk adımı olarak kullanılır: önce uçtan uca çalışan en küçük sürüm (MVP) kurulur |

**2.4. UYGUN YÖNTEMİN SEÇİMİ**

Seçilen yöntem Artırımlı Model'dir. Önce gereksinimler, sistem analizi ve genel tasarım tek seferde belgelenir; ardından sistem parçalara ayrılır ve her parça sırayla kodlanır, test edilir ve bir öncekinin üzerine eklenir. İlk parça, uçtan uca çalışan en küçük sürümdür (MVP). Bu yöntem belgelemenin başta tamamlanmasını, kodlamanın ise adım adım ilerlemesini sağladığı için tek kişilik ekibe ve 15 günlük süreye uygundur.

**2.4.1. MEVCUT SİSTEM İLE KARŞILAŞTIRILMASI VE DOĞRULANMASI**

2.2'deki özellik matrisine göre önerilen sistem 6 özellikten 5'inde mevcut sistemde bulunmayan ya da personelin deneyimine bağlı bir işi otomatik hâle getirmektedir. Önerinin geçerliliği iki noktaya dayanır: çözülen problem kaynaklarla doğrulanmıştır (bkz. 1.1.1 ve 1.2) ve kazanç çevrim sayısıyla ölçülebilir biçimde gösterilecektir.

**2.4.2. PAYDAŞ ANALİZİ VE BEKLENTİLERİ**

Ana paydaş grupları, beklentileri ve mevcut durumdaki sorunları 1.1.1.3'te verilmiştir. Paydaşların beklentileri bazı noktalarda birbiriyle çatışmaktadır:

| Çatışan beklenti | Taraflar | Çözüm |
| --- | --- | --- |
| Doğruluk ve hız | Personel (doğru anlama) ve VY sistemi (hızlı cevap) | Küçültülmüş vektör ve özel komut; doğruluk kaybı ölçülür (≤ 5 puan) |
| Güçlü model ve küçük donanım | Doğruluk ve maliyet | Büyük model yalnızca vektör üretir; karar küçük bir sınıflandırıcıda verilir |
| Yapay zekâ ile kod üretimi ve güvenilirlik | Geliştirme hızı ve doğruluk | Üretilen kod Python referansıyla test edilir; elle yazılan sürüm yedektir |

**2.4.3. MEVCUT SİSTEMİN KAPSAMLI DEĞERLENDİRMESİ**

| Boyut | Değerlendirme (ayrıntısı 1.1.6 ve 1.2'de) |
| --- | --- |
| İşlevsellik | Önceliklendirme tamamen personele bağlıdır; tekrar çağrılar elle birleştirilir |
| Teknik altyapı | Güncel ve yerli bir yazılım vardır; kurum sistemleriyle entegrasyon ve araç takibi kısmidir |
| Operasyonel verimlilik | Personele ulaşan her 10 çağrıdan yaklaşık 4'ü asılsızdır; ekip çıkış süresi ortalaması 86,98 saniyedir |
| Kullanıcı deneyimi | Panik, şive ve adresin tekrar sorulması personeli ve arayanı zorlar |
| Veri yönetimi | Kayıt süreleri yönetmelikle belirlenmiştir; etiketli çağrı verisi kamuya açık değildir |
| Güvenlik | Kişisel verilerin gizliliği yönetmelikle güvence altındadır; ayrıntılı denetim bilgisi kamuya açık değildir |

Bu değerlendirme, mevcut sistemin altyapı açısından yeterli olduğunu, ancak önceliklendirme ve asılsız çağrı yönetiminde karar desteğine ihtiyaç duyduğunu göstermektedir.

**2.4.4. ALTERNATİF ÇÖZÜM SENARYOLARI VE PROJE YÖNTEMLERİNİN DEĞERLENDİRMESİ**

**Çözüm alternatifleri**

| Alternatif | Güçlü yönleri | Zayıf yönleri |
| --- | --- | --- |
| A – Mevcut sistemin sürdürülmesi | Ek maliyet ve geçiş riski yoktur | Tespit edilen sorunlar devam eder |
| B – Yalnızca anahtar kelimeyle puanlama | Basit, hızlı ve açıklanabilir | Listede olmayan ifadelerin anlamını kaçırır; şiveye ve yazım hatasına duyarlıdır |
| C – Tamamen LLM ile sınıflandırma (bulutta) | Metni güçlü şekilde anlar | Yavaş ve pahalıdır; kararın açıklanması zordur; veri kurum dışına çıkar; hatalı çıktı (halüsinasyon) riski vardır |
| D – Önerilen hibrit sistem (anlam + kelime, karar desteği) | İki bağımsız kanal; açıklanabilir puan; tüm modeller yereldir; biri çökerse diğeri devam eder | Daha karmaşıktır; etiketli test verisi gerektirir |

**Karşılaştırma kriterleri**

| Kriter | A | B | C | D |
| --- | --- | --- | --- | --- |
| Anlam doğruluğu | Düşük | Orta | Yüksek | Yüksek |
| Açıklanabilirlik | — | Yüksek | Düşük | Yüksek |
| Hız | — | Yüksek | Düşük | Yüksek |
| Veri gizliliği | Yüksek | Yüksek | Düşük | Yüksek (yerel modeller) |
| Maliyet | Yok | Düşük | Yüksek | Düşük |
| Arızaya dayanıklılık | — | Orta | Düşük | Yüksek |

D alternatifi tüm kriterlerde orta ya da yüksek değer aldığı için seçilmiştir. Bu sistem D alternatifinin anlam kanalını sağlar; kelime kanalı VY sistemindedir. Proje yöntemlerinin karşılaştırılması 2.3'te verilmiştir.

**2.4.5. YÖNTEMLERİN KARŞILAŞTIRILMASI**

- **Yeni yetenekler:** Metinden olay türü ve anlam puanı; bir çağrının işlemcideki yolculuğunun görselleştirilmesi; mimari kararların etkisinin çevrim sayısıyla ölçülmesi.
- **Teknolojik ve mimari farklar:** Benzerlik hesabını hızlandıran özel komuta sahip hibrit mimari; RISC ve CISC ile karşılaştırma; yapay zekânın işlemci içinde (dallanma tahmini) ve program üretiminde kullanılması.
- **Stratejik ve operasyonel faydalar:** Aynı donanımla daha çok çağrının işlenmesi; afet anlarında çağrı patlamasına karşı hazırlık.
- **Kullanılabilirlik:** Simülasyon görüntüleyici ve tek ekranda okunan karşılaştırma tabloları (bkz. 1.5.1.2).
- **Ölçeklenebilirlik ve esneklik:** Yeni olay türleri kütüphaneye örnek eklenerek tanıtılır; mimari değişince program yapay zekâ ile yeniden üretilebilir.
- **Veri yönetimi ve geçiş stratejisi:** Sistem bağımsız bir servistir; VY ile sözleşme dışında bağı yoktur.
- **Yasal ve düzenleyici uyum:** Kurgusal veri ve yerel modeller kullanılır (bkz. 1.1.2.6 ve 1.7).

**2.4.6. MALİYET VE ZAMAN ANALİZLERİNİN DEĞERLENDİRİLMESİ**

- **Maliyet analizi:** Prototipin doğrudan ve dolaylı maliyeti 0 TL'dir; tek gerçek maliyet 1 kişi × 15 günlük emeğidir (bkz. 1.1.2.5 ve 1.1.5.1).
- **Zaman analizi:** 15 günlük plan sıralı bir kritik yola sahiptir ve yedek gün içermez (bkz. 1.1.2.8).
- **Değerlendirme:** Bütçe hedefi karşılanmaktadır. Takvim risklidir; ancak önce MVP'nin (veri hattı ve Python referansı) kurulması ve isteğe bağlı işlerin (forwarding, perceptron tahminci, CISC kipi, cache) ertelenebilmesi sayesinde uygulanabilir kabul edilmiştir.

**2.4.7. RİSKLERİN, FIRSATLARIN VE ETKİLERİN KARŞILAŞTIRMALI DEĞERLENDİRMESİ**

| Boyut | Mevcut durumun devamı | Yeni sisteme geçiş |
| --- | --- | --- |
| Riskler | Olayın anlaşılması kişiye bağlı kalır | Yanlış olay türü, yapay zekâ arızası (önlemleri 1.6'da) |
| Fırsatlar | — | Daha hızlı anlama; yapay zekâ hesapları için özelleşmiş donanım tasarımı deneyimi |
| İnsan faktörü | Alışılmış düzen korunur | Personel için görünen değişiklik yalnızca anlam puanıdır |
| Çevre ve sürdürülebilirlik | — | Daha az çevrimle daha az enerji; gerçek kullanımda ekran kartlı sunucunun enerji tüketimi eklenir |

**2.4.8. DOĞRULAMA METODOLOJİSİ VE KABUL KRİTERLERİNİN TANIMLANMASI**

**Başarı kriterleri:** 1.5'te tanımlanan kalite ve performans kriterleri kabul kriteri olarak kullanılır.

**Gereksinimlerin izlenebilirliği**

| Hedef | Doğrulama yöntemi |
| --- | --- |
| H1 – Olay türü ve anlam puanı | Test bölümünde doğruluk; kaçırılan kritik çağrı sayısı; 64 / 128 / 256 boyut karşılaştırması |
| H2 – Hibrit mimari | Aynı programın RISC, CISC ve hibrit kipte komut sayısı, çevrim ve CPI karşılaştırması |
| H3 – Veri akışı simülasyonu | Bir çağrının görüntüleyicide aşama aşama oynatılması; iz kaydının elle doğrulanması |
| H4 – İşlemcide ve üretimde yapay zekâ | Perceptron ile 2-bit tahminin isabet karşılaştırması; AI-3 kodu ile elle kodun çevrim karşılaştırması |
| H5 – VY ile sözleşme | Doğru biçim, bozuk girdi ve zaman aşımı testleri |

**Test stratejisi**

- **Teknik doğrulama:** Her komut için küçük test programları; assembler çıktısının elle hesaplanan kodla karşılaştırılması; temel komutların RARS ile doğrulanması; simülatörün Python referansıyla birebir karşılaştırılması.
- **Performans testi:** Normal gün (1000 çağrı) ve afet senaryosu (10 bin çağrı) benchmark'ları.
- **Güvenlik testi:** İçinde talimat bulunan ve bozuk test çağrılarıyla servisin davranışı denenir.
- **Kullanıcı kabul testi:** Demo senaryoları uçtan uca çalıştırılır.
- **Entegrasyon doğrulaması:** Bir çağrının VY'den gelip olay türüyle geri dönmesine kadar tüm yolu izlenir.

**Yol haritası:** MVP (veri hattı + Python referansı) → assembler ve tek çevrimli işlemci → pipeline → özel komut ve CISC → tahminci → AI-3 → ölçümler → rapor ve teslim.

**2.4.9. YÖNETİCİLERİN ONAYI**

- **Sunum hazırlığı:** Analiz bulguları, seçilen çözüm (D alternatifi), yöntem, maliyet ve zaman planı bir sunum hâline getirilir; sunuma canlı demo eklenir.
- **Sunum ve tartışma:** Onay mercii (bkz. 2.2.2) sunumu değerlendirir; sorular ve itirazlar kayıt altına alınır.
- **Onay veya revizyon:** Revizyon talepleri bu belgeye işlenir ve ilgili bölümler güncellenir; onay alındıktan sonra tasarım aşamasına geçilir.

**2.4.10. KARAR SÜRECİ**

**2.4.10.1. SONUÇ VE ÖNERİLER**

**Bulguların özeti**

- Mevcut 112 sisteminde olayın ne olduğunun anlaşılması tamamen personele bağlıdır; kamuya açık kaynaklarda metinden olay türü çıkaran bir sistem bulunmamaktadır.
- Panik, şive ve asılsız çağrılar anlamayı zorlaştırmakta; afet anlarında çağrı sayısı katlanmaktadır.
- Proje teknik, ekonomik, yasal ve etik açıdan uygulanabilirdir; takvim ise risklidir.

**Nihai karar ve gerekçesi**

Hazır bir anlam modeli ile kendi eğittiğimiz bir sınıflandırıcıyı birleştiren ve bu sınıflandırıcıyı, benzerlik hesabı için özel komut eklenmiş hibrit bir işlemcide çalıştıran bir sistem geliştirilecektir. Mimarinin etkisi RISC ve CISC ile karşılaştırılarak ölçülecektir. Geliştirme, MVP ile başlayan artırımlı bir yöntemle yapılacaktır.

**Uygulama için öneriler**

- Sonuç yalnızca öneri olarak sunulmalı; VY'deki kelime puanıyla birlikte kullanılmalıdır.
- Olay kütüphanesi düzenli olarak genişletilmeli ve sınıflandırıcı yeniden eğitilmelidir.
- Özel komutun gerçek bir çipte etkisi, ileride bir donanım tanımlama dili (ör. Verilog) ile doğrulanabilir.

**Sonraki adımlar ve izleme**

Bir sonraki aşama tasarımdır: komut seti, özel komutun tanımı, bellek yapısı (Harvard ya da tek bellek) ve simülatörün modülleri bu aşamada belirlenecektir. İlerleme, 1.6.2.3'te tanımlanan günlük kontroller ve kontrol noktalarıyla izlenecektir.

**2.5.  YENİ PROJE PLANLAMA**

**2.5.1.1.  PLANLAMA RAPORLARININ HAZIRLANMASI**

Yöneticilerden onay alındıktan ve temel çözüm yönü belirlendikten sonra, projenin detaylı planlamasına geçilir. Ancak bu planlamanın hemen öncesinde, çözümleme aşamasında elde edilen derinlemesine bilgiler ışığında fizibilite çalışmaları bir kez daha gözden geçirilir ve detaylandırılır. Bu, seçilecek çözüm yolunun ve dolayısıyla proje planının sağlam temellere oturtulmasını sağlar.

2.5.1.2.  **FİZİBİLİTE**

Çözümleme aşamasında, kurumun mevcut işleyişi, sorun alanları, ihtiyaçları ve hedefleri detaylı bir şekilde analiz edilir. Bu analizler sonucunda ortaya çıkan bilgiler, fizibilite çalışmalarının daha keskin ve odaklı yapılmasını sağlar. Artık genel bir "proje yapılabilir mi?" sorusundan ziyade, "Belirlenen bu ihtiyaçları karşılayacak ve analiz edilen sorunları çözecek potansiyel çözümler ne kadar uygulanabilir ve mantıklıdır?" sorusuna yanıt aranır.

Kurumsal ve kültürel fizibilite, teknolojik fizibilite, yasal fizibilite, finansal fizibilite, zamansal fizibilite, çevresel fizibilite, Pazar (market) fizibilitesi bu bölümde yapılır.

3. **TASARIM**

   **3.1. UYGULAMA, İZLEME VE DEĞERLENDİRME**

   **3.1.1. YAZILIMIN UYGULANMASI**

   **3.1.1.1. PROJE EKİBİNİN ATANMASI**

Bu bölümde proje yönetimi takımı, proje yöneticisi atanması gibi tüm görevlerin dağılımı yapılır.

**3.1.1.2.  ZAMAN PLANLAMASI**

Bu bölümde proje faz planlaması yani proje yaşam döngüsü aşamaları uygulanır.

**3.1.1.3.  UYGULAMANIN GERÇEKLEŞTİRİLMESİ**

Yazılımın tasarımdan gerçeğe dönüştüğü bu aşama, detaylı planlama ve sürekli kalite kontrol gerektirir. Burada odak noktamız, yazılımın kodlanması, entegrasyonu ve son kullanıcıya hazır hale getirilmesi süreçleridir.

Detaylı tasarım ve modül geliştirme, kodlama standartları ve en iyi uygulamalar, dağıtım ve kurulum bu aşamada gerçekleştirilir.

**3.1.1.4. TEST VE UYGUNLUK KONTROLLERİ**

Yazılımın kalitesini, güvenilirliğini ve gereksinimlere uygunluğunu garanti altına almak için kapsamlı test ve uygunluk kontrolleri yapılır. Bu süreç, farklı seviyelerde ve amaçlarla gerçekleştirilen testleri içerir. Test süreçleri ve uygunluk kontrolleri bu aşamada yapılır.

4. **GERÇEKLEŞTİRME AŞAMASI**

Gerçekleştirme, sistem geliştirme yaşam döngüsünün (SDLC) kritik aşamalarından biridir ve yeni sistemin operasyonel hale getirilmesi sürecini kapsar. Bu aşama, geliştirilen sistemin test edilmesi, onaylanması ve üretime alınması süreçlerini içerir.

**4.0. SİSTEM GERÇEKLEŞTİRME**

**4.1.  SONUÇLANDIRMA**

Sonuçlandırma süreci, sistem geliştirme projelerinin son aşamasında yapılan kritik faaliyetleri kapsar. Bu süreç, sistemin tam olarak hazır olduğunu garantileyen kapsamlı bir değerlendirme ve onay sürecidir

**4.1.1. ESKİ SİSTEMDEN YENİ SİSTEME GEÇİŞ**

Sistem geçişi, organizasyonlar için en kritik ve riskli süreçlerden biridir. Hayatımızın her alanında yapacak olduğumuz değişiklikler küçük dahi olsalar bizi korkuturlar prensibine paralel olarak, sistem geçişleri de dikkatli planlanması gereken süreçlerdir.

**4.1.2. UYGUNLUK TESTLERİ**

Uygunluk testleri, sistemin belirlenen gereksinimleri karşılayıp karşılamadığını doğrulayan kritik süreçlerdir. Bu testler, sistem testleri ve kabul testleri olmak üzere iki ana kategoride gerçekleştirilir.

**4.1.3. ONAY**

Onay süreci, sistem gerçekleştirme aşamasının son adımıdır ve sistemin üretime geçmesi için gerekli tüm onayların alınmasını kapsar.

5. **İZLEME VE DEĞERLENDİRME**

   **5.1. İZLEME**

İzleme, bir sistemin, uygulamanın veya altyapının sürekli olarak performansını, durumunu ve davranışını gözlemleme sürecidir. Amacı, potansiyel sorunları proaktif olarak tespit etmek, anormallikleri belirlemek ve sistemin sağlığı hakkında gerçek zamanlı, eyleme geçirilebilir bilgi sağlamaktır. Bu, sistemin mevcut durumu hakkında sürekli bir farkındalık yaratır ve olası aksaklıkların önceden belirlenmesine olanak tanır.

**5.2. DEĞERLENDİRME**

Değerlendirme, izleme verilerini analiz ederek, belirlenen hedeflere ne kadar ulaşıldığını, sistemlerin veya süreçlerin ne kadar etkin çalıştığını, beklenen faydaların sağlanıp sağlanmadığını ve iyileştirme alanlarını belirleme sürecidir. İzlemeden elde edilen ham verilerle daha derinlemesine bir analiz, yorumlama ve yargılama yapılır. Bu süreç, stratejik kararlar almak için temel oluşturur.

6. **BAKIM AŞAMASI**

   **6.1. PERFORMANS İZLEME VE DEĞERLENDİRME**

   **6.1.1. SİSTEM BAŞARIM ÖLÇÜTLERİNİN SÜREKLİ İZLENMESİ**

Yanıt süresi, işlemci ve bellek kullanımının dakika dakika takip edilmesi, anlık veri toplama sistemlerinin kurulması

**6.1.2. KULLANICI DENEYİMİ ÖLÇÜTLERİNİN TAKİBİ**

Sayfa yükleme sürelerinin, hata oranlarının ve kullanıcı memnuniyet anketlerinin düzenli analizi

**6.1.3. SİSTEM KAYNAKLARININ KULLANIM ÇÖZÜMLEMESİ**

Donanım kaynaklarının ne kadar verimli kullanıldığının hesaplanması, gereksiz kaynak tüketiminin tespit edilmesi

**6.1.4. BAŞARIM EĞİLİMLERİNİN ÇÖZÜMLENMESİ**

Geçmiş verilerle karşılaştırma yaparak sistem performansındaki değişimlerin grafiksel olarak takip edilmesi

**6.1.5. DARBOĞAZ NOKTALARININ TESPİTİ**

Sistemde yavaşlamaya neden olan kritik noktaların belirlenmesi ve öncelik sırasına göre listelenmesi

**6.1.6. HİZMET SEVİYESİ ANLAŞMASI UYUMLULUĞU KONTROLÜ**

Müşterilerle yapılan performans sözleşmelerinin karşılanıp karşılanmadığının kontrolü**	**

**6.2. HATA TESPİTİ VE DÜZELTME**

**6.2.1. SİSTEM GÜNLÜKLERİNİN DÜZENLİ İNCELENMESİ**

Hata kayıtlarının günlük olarak gözden geçirilmesi, anormal durumların belirlenmesi

**6.2.2. HATA RAPORLARININ ÇÖZÜMLENMESİ**

Kullanıcılardan gelen hata bildirimlerinin kategorilere ayrılması ve önem derecesine göre sıralanması

**6.2.3. KRİTİK HATALARIN ACİL MÜDAHALE İLE ÇÖZÜLMESİ**

Sistemi durduran veya güvenlik açığı oluşturan hataların 24 saat içinde giderilmesi

**6.2.4. KÜÇÜK HATALARIN PLANLI BAKIM DÖNEMLERİNDE GİDERİLMESİ**

Sistemin çalışmasını engelmeyen hataların haftalık bakım pencerelerinde çözülmesi

**6.2.5. KÖK NEDEN ÇÖZÜMLEMESİNİN YAPILMASI**

Hatanın gerçek nedeninin bulunması için detaylı araştırma yapılması, benzer hataların önlenmesi

**6.2.6. HATA TEKRARINI ÖNLEYİCİ TEDBİRLERİN ALINMASI**

Aynı hatanın tekrar oluşmaması için sistem yapılandırması ve kod değişiklikleri yapılması

**6.2.7. HATA TAKİP SİSTEMLERİNİN KULLANILMASI**

Her hatanın kayıt altına alınması, çözüm sürecinin takip edilmesi ve raporlama yapılması

**6.3. VERİ YEDEKLEME VE GÜVENLİK**

**6.3.1. OTOMATİK YEDEKLEME SİSTEMLERİNİN KONTROLÜ**

Günlük, haftalık ve aylık yedekleme işlemlerinin başarıyla çalışıp çalışmadığının kontrolü

**6.3.2. YEDEKLEME STRATEJİLERİNİN TEST EDİLMESİ**

Yedeklenen verilerin gerçekten geri yüklenebilir olup olmadığının düzenli test edilmesi

**6.3.3. VERİ GERİ YÜKLEME TESTLERİNİN YAPILMASI**

Farklı senaryolar için veri kurtarma işlemlerinin denenmesi ve sürelerin ölçülmesi

**6.3.4. GÜVENLİK AÇIKLARININ TARANMASI**

Sistem zafiyetlerinin otomatik araçlarla tespit edilmesi, güvenlik boşluklarının kapatılması

**6.3.5. SIZMA TESTLERİNİN GERÇEKLEŞTİRİLMESİ**

Sistemin dışarıdan saldırılara karşı dayanıklılığının test edilmesi

**6.3.6. ERİŞİM KONTROLLERİNİN GÖZDEN GEÇİRİLMESİ**

Kullanıcı yetkilerinin gözden geçirilmesi, gereksiz yetkilerin kaldırılması

**6.3.7. GÜVENLİK YAMALARININ UYGULANMASI**

İşletim sistemi ve yazılım güncellemelerinin zamanında yapılması

**6.3.8. ŞİFRELEME PROTOKOLLERİNİN GÜNCELLENMESİ**

Veri koruma yöntemlerinin en güncel standartlara uygun hale getirilmesi

**6.4. KOD YENİDEN YAPILANDIRMA VE EN İYİLEME**

**6.4.1. KODUN YENİDEN YAPILANDIRILMASI**

Mevcut program kodunun daha anlaşılır ve sürdürülebilir hale getirilmesi

**6.4.2. GEREKSİZ KOD PARÇALARININ TEMİZLENMESİ**

Kullanılmayan fonksiyonların, değişkenlerin ve kod bloklarının silinmesi

**6.4.3. ALGORİTMALARIN EN İYİLENMESİ**

Program mantığının daha hızlı çalışacak şekilde yeniden yazılması

**6.4.4. KOD KALİTESİ ÖLÇÜTLERİNİN İYİLEŞTİRİLMESİ**

Kod okunabilirliği, test edilebilirlik ve bakım kolaylığının artırılması

**6.4.5. TASARIM KALIPLARININ UYGULANMASI**

Yazılım geliştirme alanında kabul görmüş çözüm yöntemlerinin kodda kullanılması

**6.4.6. KOD KUSURLARININ GİDERİLMESİ**

Kötü programlama alışkanlıklarının tespit edilip düzeltilmesi

**6.4.7. TEKNİK BORCUN AZALTILMASI**

Gelecekte sorun çıkarabilecek geçici çözümlerin kalıcı hale getirilmesi

**6.5. VERİ TABANI BAKIMI**

**6.5.1. DİZİNLERİN YENİDEN OLUŞTURULMASI VE EN İYİLENMESİ**

Veri tabanı arama hızını artıran yapıların güncellenmesi ve optimize edilmesi

**6.5.2. VERİ TABANI PARÇALANMASININ GİDERİLMESİ**

Dağınık haldeki veri bloklarının düzenlenmesi, disk kullanımının optimize edilmesi

**6.5.3. ESKİ KAYITLARIN ARŞİVLENMESİ**

Aktif olarak kullanılmayan verilerin ayrı bir depolama alanına taşınması

**6.5.4. VERİ BÜTÜNLÜĞÜ KONTROLLERİNİN YAPILMASI**

Verilerin tutarlılığının kontrol edilmesi, bozuk kayıtların tespit edilmesi

**6.5.5. VERİ TABANI İSTATİSTİKLERİNİN GÜNCELLENMESİ**

Sorgu planlayıcının doğru kararlar verebilmesi için güncel bilgilerin sağlanması

**6.5.6. SAKLI YORDAMLARIN EN İYİLENMESİ**

Veri tabanında çalışan program parçalarının performansının artırılması

**6.5.7. VERİ TABANI BOYUTUNUN KONTROL EDİLMESİ**

Depolama alanı kullanımının takip edilmesi, gerektiğinde alan genişletme işlemlerinin yapılması

**6.6. SİSTEM KAYNAKLARININ EN İYİLENMESİ**

**6.6.1. BELLEK SIZINTILARININ TESPİTİ VE DÜZELTİLMESİ**

Programların kullandığı belleği geri vermemesi sorunlarının çözülmesi

**6.6.2. DİSK ALANININ TEMİZLENMESİ**

Gereksiz dosyaların silinmesi, boş alan oluşturmak için temizlik işlemlerinin yapılması

**6.6.3. GEÇİCİ DOSYALARIN SİLİNMESİ**

Sistem tarafından oluşturulan ve artık ihtiyaç duyulmayan dosyaların kaldırılması

**6.6.4. GÜNLÜK DOSYALARININ DÖNDÜRÜLMESİ**

Sürekli büyüyen log dosyalarının belirli boyutlarda tutulması için otomatik arşivleme

**6.6.5. AĞ TRAFİĞİNİN ÇÖZÜMLENMESİ**

&#9;Veri akışının incelenmesi, gereksiz ağ kullanımının tespit edilmesi

**6.6.6. ÖNBELLEK MEKANİZMALARININ EN İYİLENMESİ**

Sık kullanılan verilerin bellekte tutulması sisteminin iyileştirilmesi

**6.6.7. YÜK DENGELEME AYARLARININ GÖZDEN GEÇİRİLMESİ**

&#9;Sistem yükünün sunucular arasında eşit dağılımının sağlanması

**6.7. LİSANS YÖNETİMİ**

**6.7.1. YAZILIM LİSANSLARININ ENVANTERİNİN TUTULMASI**

Kullanılan tüm yazılımların lisans bilgilerinin kayıt altında tutulması

**6.7.2. LİSANS YENİLEME TARİHLERİNİN TAKİBİ**

Süre dolacak lisansların önceden tespit edilmesi ve yenileme işlemlerinin planlanması

**6.7.3. LİSANS UYUMLULUĞUNUN SAĞLANMASI**

Yasal gerekliliklere uygun olarak yazılım kullanımının denetlenmesi

**6.7.4. KULLANILMAYAN LİSANSLARIN TESPİT EDİLMESİ**

Gereksiz yere ödenen lisans ücretlerinin belirlenmesi ve iptal edilmesi

**6.7.5. LİSANS MALİYETLERİNİN EN İYİLENMESİ**

Daha uygun fiyatlı alternatiflerin araştırılması ve maliyet azaltma çalışmaları

**6.7.6. AÇIK KAYNAK BİLEŞENLERİN LİSANS KONTROLÜ**

Ücretsiz yazılımların kullanım şartlarına uygunluğun kontrol edilmesi

**6.8. BELGELENDİRME GÜNCELLEME**

**6.8.1. SİSTEM DEĞİŞİKLİKLERİNİN BELGELERE İŞLENMESİ**

Yapılan her değişikliğin teknik dokümanlarda güncellenmesi

**6.8.2. UYGULAMA PROGRAMLAMA ARAYÜZÜ BELGELERİNİN GÜNCELLENMESİ**

Sistem entegrasyonu için gerekli teknik bilgilerin güncel tutulması

**6.8.3. KULLANICI KILAVUZLARININ GÖZDEN GEÇİRİLMESİ**

Son kullanıcılar için hazırlanan yardım belgelerinin güncellenmesi

**6.8.4. TEKNİK BELGELENDİRMENİN GÜNCEL TUTULMASI**

Sistem mimarisi, kurulum ve yapılandırma belgelerinin revize edilmesi

**6.8.5. SORUN GİDERME REHBERLERİNİN GÜNCELLENMESİ**

Yaygın sorunların çözüm yöntemlerinin dokümanlara eklenmesi

**6.8.6. MİMARİ ŞEMALARININ REVİZE EDİLMESİ**

&#9;Sistem bileşenlerinin görsel temsillerinin güncel hale getirilmesi

7. **SÜREÇ YÖNETİMİ VE KOORDİNASYON**

   **7.1. İLETİŞİM VE KOORDİNASYON**

   **7.1.1. PAYDAŞ İLETİŞİM MATRİSİ**

Her paydaş grubuna hangi bilgilerin, ne sıklıkla verileceğinin planlanması

**7.1.2. DÜZENLİ DURUM TOPLANTILARI**

Proje ilerlemesinin takip edilmesi için periyodik toplantıların düzenlenmesi

**7.1.3. YÜKSELTME PROSEDÜRLERİ**

Sorunların hangi seviyede kime iletileceğinin önceden belirlenmesi

**7.1.4. İLETİŞİM ŞABLONLARI**

Standart bilgilendirme formatlarının hazırlanması, tutarlı iletişimin sağlanması

**7.1.5. ZAMAN ÇİZELGESİ KOORDİNASYONU**

Farklı ekiplerin çalışmalarının birbiriyle uyumlu hale getirilmesi

**7.1.6. EKİPLER ARASI İŞ BİRLİĞİ**

Farklı departmanların ortak çalışması için gerekli süreçlerin kurulması

**7.2. KALİTE GÜVENCESİ**

**7.2.1. KOD İNCELEME SÜREÇLERİ**

Yazılan kodların deneyimli programcılar tarafından kontrol edilmesi

**7.2.2. KALİTE KAPILARININ TANIMI**

Her aşamada geçilmesi gereken minimum kalite kriterlerinin belirlenmesi

**7.2.3. TEST STANDARTLARI**

Test süreçlerinin nasıl yapılacağının standartlaştırılması

**7.2.4. KALİTE ÖLÇÜTLERİNİN TAKİBİ**

Proje boyunca kalite seviyesinin sürekli izlenmesi

**7.2.5. HATA YÖNETİMİ**

Tespit edilen hataların nasıl kategorilendirileceği ve çözüleceğinin planlanması




