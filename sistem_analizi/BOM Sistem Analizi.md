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
- Yapay zekâ çıkarımı 8-bit tamsayılarla, toplamlar daha geniş bir yazmaçta tutularak doğruluk kaybı az olacak şekilde yapılabilir (kaynak 3 ve 4). Kendi ölçümümüz de bunu destekler (hazırlık betiğiyle 14 Aralık'ta ölçülmüştür): aynı 128 boyutlu vektörde ondalıklı sayılardan 8-bit'e geçiş doğruluğu yalnızca 0,5 puan düşürmüştür (%76,7 → %76,2).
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
| Teknik | Kurumun bilgi işlem birimi | Az kaynakla çalışan, kurum içinde barındırılabilen bir sistem | 128 boyut, 8-bit sayılar, küçük ekran kartında çalışması planlanan yerel modeller |
| Teknik | İşlemci ve donanım tasarımcıları | Bir mimari değişikliğin etkisini ölçülebilir biçimde görmek | RISC / CISC / hibrit karşılaştırması, çevrim ve CPI ölçümleri |
| Dış | Arayan vatandaş | Derdinin, nasıl anlatırsa anlatsın, doğru anlaşılması | Şive ve paniğe dayanıklı anlam modeli |
| Düzenleyici | İçişleri Bakanlığı, KVKK | Kişisel ve sağlık verisinin kurum dışına çıkmaması (Md. 22; KVKK Md. 6, 9) | Tüm modeller yerel; servis metni saklamaz |

**1.1.1.4. mevcut sistemin takip edilmesi(gözlem)**

Bu sistem için 112 merkezlerinde gözlem yapılmamıştır. Çağrının sistemdeki yolculuğu ve hesap yükü, 1.1.1.1'deki belgelerden ve mimari kaynaklarından çıkarılmıştır.

**1.1.2.  fizibilite ve risk değerlendirme raporu**

**1.1.2.1. mantıksal fizibilite**

**Problemin doğrulanması**

Mevcut 112 sisteminde çağrının ne olduğuna çağrı alıcı karar verir (Yönetmelik Md. 12). İncelenen kamuya açık belgelerde metinden olay türünü otomatik çıkaran bir sistem bulunmamıştır. Kararı zorlaştıran etkenler:

- [2026 Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497) verilerine göre merkezlere gelen çağrıların ancak %37,58'i gerçek bir olaydır; bu, hesap gücünün büyük kısmının sonuç üretmeyen çağrılara gittiğini gösterir (%28,83 asılsız, %33,59 anons sırasında kapanan).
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
- 128 boyuta indirilmiş ve 8-bit'e çevrilmiş vektörler, tam boyuta yakın doğruluk verir (hazırlık betiğiyle 14 Aralık'ta ölçülmüştür: 1024 boyut %79,8, 128 boyut 8-bit %76,2; fark 3,6 puan).
- Python ile yazılan bir simülatör, işlemcinin davranışını çevrim düzeyinde doğru taklit eder (varsayımsal; RARS ile karşılaştırılarak doğrulanacaktır).

**Fayda mantığı (ön analiz)**

Olay türünün hızlı ve doğru belirlenmesi aciliyet kararını kısaltır. İşlemci düzeyindeki hızlanma, aynı donanımla daha çok çağrının işlenmesini sağlar; bu özellikle afet anındaki çağrı patlamasında önemlidir.

**1.1.2.2. TEKNİK FİZİBİLİTE**

**Mevcut altyapıya genel bakış**

112 merkezleri İçişleri Bakanlığı'nın geliştirdiği Yeni Nesil 112 yazılımıyla ve genel amaçlı sunucularla çalışır. Önerilen sistem bu altyapının yerine geçmez; tek bir dizüstü bilgisayarda çalışan bağımsız bir prototiptir. Tasarlanan işlemci gerçek bir çip değil, yazılımla taklit edilen (simüle edilen) bir işlemcidir.

**Donanım ve ağ gereksinimleri (ön değerlendirme)**

- Anlam modeli (bge-m3) ve yerel LLM (AI-3)'ün 4 GB belleğe sahip dizüstü ekran kartında (RTX 3050) çalışacağı varsayılmaktadır (varsayımsal; bge-m3 şu an yalnızca işlemcide denenmiştir). Simülatör ve servis sıradan işlemcide çalışır.
- İnternet yalnızca modellerin bir kez indirilmesi için gereklidir. Çağrı verisi bilgisayardan dışarı çıkmaz.
- Özel donanım gerekmez; işlemciye eklenen özel komut gerçek bir çipte değil, simülatörde çalışır.

**Sistemin katmanları**

| Zaman | Katman | Ne yapar |
| --- | --- | --- |
| Hazırlık (bir kez) | Vektör hazırlığı | Örnek metinler bge-m3 ile vektöre çevrilir, PCA öğrenilir (1024 → 128) |
| | Sınıflandırıcı eğitimi (AI-6) | 18 olay türü için 18 × 128 ağırlık öğrenilir, 8-bit'e çevrilir (18 × 128 = 2.304 bayt, ~2,3 KB) |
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
| Servis → bge-m3 | Python çağrısı | Ekran kartında (planlanan; şu an işlemcide çalışıyor) |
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
| Anlam modeli (AI-1) | bge-m3 (yerel, çok dilli) + PCA ile 128 boyut + 8-bit | multilingual-E5, API tabanlı embedding | Türkçede yeterli bulunmuştur; internetsiz çalışır; ölçümde 1024 boyuttan 128 boyut 8-bit'e geçiş, boyut küçültme ve 8-bit'in toplam etkisiyle 3,6 puan kaybettirmiştir |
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
| Sayı sistemleri, bit işlemleri | Öğreniliyor | İlgili kod (sayılar ve referans sınıflandırıcı) yazılırken öğrenilir |
| RISC-V assembly, pipeline, hazard, dallanma tahmini, cache | Öğreniliyor | Teori oturumları |
| PCA, sınıflandırıcı, perceptron, LLM ile kod üretimi | Yeni | Yapay zekâ teorisi oturumu |

**Tedarikçi durumu ve riskler**

- Sınıflandırma ve simülasyon tümüyle yerel makinede yapılır; bir çağrının işlenmesi internet bağlantısına ya da dış bir servisin kotasına bağlı değildir.
- Ekran kartının belleği 4 GB'tır. LLM'in (7B) bu belleğe tam sığmayacağı ve bir kısmının işlemcide çalışacağı tahmin edilmektedir (varsayımsal; Ollama kurulunca ölçülecektir); program yalnızca bir kez üretildiği için bu yavaşlık kabul edilebilir.

**Lisans ve maliyet**

Simülatör, assembler ve modellerin hepsi açık kaynak araçlarla geliştirilir; donanım için de ek bir lisans gerekmez (0 TL). Lisans ayrıntıları 1.7.1.2'dedir.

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

- Olay kütüphanesine yeni örnek eklendiğinde vektör hazırlığı ve eğitim betikleri yeniden çalıştırılır (birkaç dakika, varsayımsal).
- Sınıflandırıcının doğruluğu her yeniden eğitimde doğrulama bölümünde ölçülür.

**Operasyonel riskler**

| Risk | Önlem |
| --- | --- |
| Gerçek bir acil çağrının yanlış olay türüne (ör. "asılsız", anlam puanı 0) atanması | Sonuç yalnızca öneridir; kelime puanı yüksekse VY'de çelişki uyarısı zorunlu çıkar; VY'de kelime puanı ikinci kanal olarak çalışır; son kararı personel verir |
| Servisin geç cevap vermesi | VY zaman sınırı koyar ve yedek yolla devam eder |
| Simülatörün hatalı sonuç üretmesi | Python referansıyla birebir karşılaştırma testleri |

**1.1.2.5. EKONOMİK FİZİBİLİTE**

**Maliyet tahmini (prototip)**

| Kalem | Maliyet | Not |
| --- | --- | --- |
| Donanım | 0 TL | Mevcut dizüstü bilgisayar kullanılır |
| Yazılım ve lisans | 0 TL | Python, RARS ve yerel modeller ücretsizdir (bkz. 1.1.2.3) |
| İnsan emeği | 1 kişi × 15 gün | İşlemci simülatörü, assembler ve sınıflandırıcıyı tek kişi geliştirir; bütçedeki tek gerçek kalem bu emektir |

**Yinelenen (işletme) maliyetler**

- Prototipte yinelenen maliyet yoktur; tüm modeller yerel çalışır.
- Gerçek kullanımda kurum içinde ekran kartlı bir sunucu gerekir. Tasarlanan işlemci gerçek bir çipe dönüştürülürse üretim maliyeti oluşur; bu, projenin kapsamı dışındadır.

**Fayda analizi**

*Niteliksel faydalar:* çağrının ne olduğunun daha hızlı ve tutarlı anlaşılması; aynı donanımla daha fazla çağrı işlenmesi (işlemci düzeyinde hızlanma).

*Örnek hesap (varsayıma dayalı):* Bir çağrının sınıflandırılması tahminen RISC mimaride ~22.600, hibrit mimaride ~3.900 çevrim sürer. 100 MHz'lik küçük bir işlemci varsayılırsa bu, çağrı başına yaklaşık 226 µs yerine 39 µs demektir; aynı çekirdek saniyede ~4.400 yerine ~25.000 çağrıyı sınıflandırabilir. Asıl kazanç normal günlerde değil, deprem gibi binlerce çağrının aynı anda geldiği anlardadır. Bu rakamlar ölçüm değil, tahmindir; gerçek değerler simülatörle ölçülecektir.

**1.1.2.6. YASAL FİZİBİLİTE**

**İlgili mevzuat**

| Mevzuat | Projeyle ilgisi |
| --- | --- |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller (Md. 12, 14) ve gizlilik (Md. 22). Sistem bu rolleri değiştirmez, yalnızca olay türü önerir |
| 6698 sayılı KVKK, Md. 6 – Özel nitelikli kişisel veriler | Sınıflandırıcıya giren metin ve ondan üretilen vektör sağlık bilgisi taşıyabilir ("kalp krizi" gibi). Bu tür veriler özel nitelikli sayılır ve Kanun'un 6. maddesindeki sınırlı durumlar dışında işlenemez; bu nedenle BOM metni ve vektörü saklamaz ([KVKK rehberi](https://www.kvkk.gov.tr/Icerik/8364/Ozel-Nitelikli-Kisisel-Verilerin-Islenme-Sartlari)) |
| 7499 sayılı Kanun (RG 12.03.2024) | 2024 değişikliğiyle 6. maddedeki şartlar AB Genel Veri Koruma Tüzüğü'ne yaklaştırılmıştır; servisin veriyi yalnızca işleyip hemen bırakması bu yaklaşıma uygundur ([kaynak](https://www.erdem-erdem.av.tr/bilgi-bankasi/kisisel-verilerin-korunmasi-kanununda-degisiklik)) |
| 6698 sayılı KVKK, Md. 9 – Yurt dışına aktarım | bge-m3 ve sınıflandırıcı aynı makinede çalıştığından vektörler ve sonuçlar makineden dışarı çıkmaz |
| Lisanslar (açık kaynak kütüphaneler ve modeller) | 1.7.1.2'de ayrıntılı ele alınacaktır |

**Yasal uyumluluk (ön değerlendirme)**

- Prototip mevzuata uyumludur: Testlerde gerçek çağrı ya da gerçek kişisel veri kullanılmaz. Tüm test çağrıları ve olay örnekleri elle üretilmiş kurgusal metinlerdir.
- Gerçek kullanımda sağlık verisi işlenir. Veri kurum içinde kalır; sistem metni işler ve saklamaz.

**Yasal riskler**

| Risk | Önlem |
| --- | --- |
| Eğitim verisinde gerçek kişisel veri kullanılması | Yalnızca kurgusal veri kullanılır |
| Sınıflandırıcının yanlış olay türü üretmesi yüzünden bir vakanın geç fark edilmesi (sorumluluk) | BOM yalnızca olay türü ve puan döndürür, karar vermez; karar VY'deki personele aittir. Her sonuç, hangi mimaride ve kaç çevrimde hesaplandığıyla birlikte döner, böylece geriye dönük izlenebilir |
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
| Anlam modelinin standart Türkçeyi daha iyi anlaması | Ağız farklılığı olan, Türkçeyi sınırlı kullanan ya da konuşma bozukluğu olan arayanlardan gelen metinler | Test verisine şiveli, panik hâlinde ve bozuk cümleler eklenir; doğruluk bu gruplar için ayrıca raporlanır |
| Eğitim verisinin bazı olay türlerinde az olması | Az temsil edilen olay türleri | Her olay türü için doğruluk ayrı ölçülür; eksik türlere örnek eklenir |

**Toplumsal etki ve kurumsal itibar**

Olumlu etkisi, çağrının daha hızlı anlaşılmasıdır. Yanlış bir olay türünün bir gecikmeye yol açma ihtimali, sonucun yalnızca öneri olarak sunulmasıyla sınırlandırılmıştır.

**1.1.2.8. ZAMAN FİZİBİLİTESİ**

Takvim 15 gündür ve teori, simülatör, ölçüm sırasıyla ilerler; her aşama bir öncekinin çıktısını kullandığı için iş paketleri paralel yürütülemez.

**Proje adımları ve tahmini süreler**

| Gün | Faz | İş |
| --- | --- | --- |
| 1 | Analiz | Sistem analizi, kapsam, akış şeması, bileşenler ve testler |
| 2 | Teori | Sayı sistemleri (ikilik, onaltılık), bit işlemleri, ikilik aritmetik |
| 3 | Teori | RISC-V temelleri, komut formatları, assembly, dallanma ve döngüler, fonksiyonlar ve yığın |
| 4 | Teori | RISC ve CISC, performans denklemi (CPI), Amdahl yasası |
| 5 | Teori | Tek çevrimli veri yolu, 5 aşamalı pipeline, hazard, forwarding, dallanma tahmini, cache; özel komut kararı |
| 6 | Teori | Yapay zekâ: embedding, PCA, sınıflandırıcı, perceptron, LLM ile kod üretimi |
| 7 | Veri hattı | Vektör hazırlığı (bge-m3, PCA, 8-bit), Python referansı, sınıflandırıcının eğitimi (AI-6) |
| 8 | Servis | VY ile sözleşmeye uygun servis; işlevsel BOM bu günün sonunda tamamlanır |
| 9 | Assembler | Komut setinin tanımı ve assembler |
| 10 | İşlemci | Tek çevrimli simülatör, RARS ile doğrulama |
| 11 | İşlemci | 5 aşamalı pipeline, hazard, stall, forwarding, iz çıktısı |
| 12 | Mimari | Sınıflandırıcının assembly programı (servis simülatöre geçer), özel komut (hibrit mimari), CISC kipi |
| 13 | Tahmin ve yapay zekâ | 2-bit ve perceptron dallanma tahmini (AI-4), AI-3 ile assembly üretimi; cache modeli (isteğe bağlı) |
| 14 | Ölçüm | Testler ve benchmark'lar (normal gün, afet), simülasyon görüntüleyici |
| 15 | Teslim | Rapor, sunum ve canlı demo provası |

**Bağımlılıklar ve kritik yol**

Teori → veri hattı → servis (işlevsel BOM) → assembler → tek çevrimli işlemci → pipeline → sınıflandırıcı programı, özel komut ve CISC → tahminci ve AI-3 → ölçümler → rapor. Özel komutun tanımı 5. günün sonunda kesinleşir; 12. gün bu karara bağlıdır.

**Kaynak planlaması (takvim odaklı)**

Her güne tek bir iş paketi düşer; günler, işlemcinin katmanlarına göre (sayılar, komut seti, veri yolu, pipeline) sıralanmıştır. Assembly ve simülatör kodunun yazımında yapay zekâ destekli araçlar kullanılır.

**Zaman kısıtları ve dış etkenler**

- Teslim tarihi henüz açıklanmadığından simülatörün çekirdek parçaları, isteğe bağlı parçalardan (cache) önce planlanmıştır.
- Teslimde simülatör canlı çalıştırılacak; bir çağrının işlemcideki yolculuğu ve mimari karşılaştırma sunumda gösterilecektir.
- Takvimde yedek gün bulunmamaktadır.

**Takvim riskleri ve önlemler**

| Risk | Önlem |
| --- | --- |
| Pipeline ve hazard işleri bir günde bitmez | Önce temel pipeline ve 2-bit tahminci tamamlanır; forwarding ve perceptron sonra eklenir |
| AI-3 özel komutu doğru kullanan kod üretemez | Elle yazılmış assembly yedek olarak hazır tutulur; AI'lı ve AI'sız karşılaştırma yine yapılabilir |
| CISC kipi yetişmez | Teorik karşılaştırma yapılır (tablo ve performans denklemi) |
| Teori günleri uzar | Mikro mimari ayrıntılar (cache, perceptron) ilgili simülatör parçası yazılırken öğrenilir |

**1.1.2.9. ÇEVRESEL FİZİBİLİTE**

- **Enerji tüketimi:** Prototip tek bir dizüstü bilgisayarda çalışır. En fazla enerjiyi anlam modelinin tüketmesi beklenir (varsayımsal; enerji bu projede ölçülmez). Vektör boyutunun küçültülmesi, 8-bit sayılar ve işlemciye eklenen özel komut hesap yükünü azaltır; bu kazanç çevrim sayısı üzerinden gösterilir.
- **Hesap yükü:** Sınıflandırma ekran kartı değil, küçük bir işlemci üzerinde tasarlanır; daha az çevrimin gerçek bir çipte daha az enerji anlamına geleceği varsayılır (varsayımsal; enerji ölçülmez).
- **Elektronik atık:** Fiziksel bir işlemci üretilmez; mimari yalnızca simülatörde denenir, bu nedenle atık oluşmaz.
- **Dolaylı etki:** Çağrının doğru anlaşılması gereksiz araç çıkışlarını azaltabilir. Bu etki ölçülmemiş olup niteliksel bir değerlendirmedir.

**1.1.2.10. PAZAR (MARKET) FİZİBİLİTESİ**

- **Pazar talebi ve hedef kitle:** Ticari bir ürün hedeflenmez; ancak sonuçlar, acil çağrı gibi yoğun anlarda hızlı sınıflandırma isteyen gömülü sistem ve donanım tasarımcıları için örnek oluşturabilir.
- **Rakip ve alternatif çözümler:** Bakanlığın kendi geliştirdiği Yeni Nesil 112 yazılımı, dünyadaki yapay zekâ destekli çağrı analiz sistemleri, akademik çalışmalar (ör. Tan, 2025) ve yapay zekâ için özelleşmiş hızlandırıcı işlemciler.
- **Gelir modeli:** Yoktur; çalışma bir bilgisayar mimarisi dersinin uygulamasıdır.
- **Pazara giriş engelleri:** Özel komutlu bir işlemcinin gerçek çipe dönüşmesi üretim maliyeti, doğrulama süreci ve yazılım desteği (derleyici) gerektirir.
- **Sınırlılık:** Pazar değerlendirmesi yalnızca mimari kararın gerçek dünyadaki karşılığını göstermek için yapılmıştır; ürünleştirme hedeflenmez.

**1.1.3. MEVCUT SİSTEMİN ADIMLARI**

**1.1.3.1. HAZIRLIK**

- **Ekip ve roller:** Mimari tasarım, simülatör, assembly programı, sınıflandırıcı eğitimi ve ölçümlerin tamamı tek kişi tarafından yapılır. Mimari konulardaki danışmanlık ders hocalarından, kod yazımındaki destek yapay zekâ araçlarından alınır.
- **Plan ve takvim:** İşlemci katmanlarına göre sıralanmış 15 günlük plan izlenir (bkz. 1.1.2.8).
- **Kaynak ve araçlar:** Python (uv), git ve GitHub, RARS 1.6, Java, bge-m3, Ollama ve yerel kod modeli.
- **Erişim ve güvenlik:** Ayarlar .env dosyasında tutulur; depoya yalnızca .env.example eklenir. Gerçek kişisel veri kullanılmaz.
- **Metodoloji:** Mimari bilgiler kaynak incelemesiyle toplanır (bkz. 1.1.1); her mimari karar simülatörde çevrim sayısıyla ölçülür. Başarı kriterleri 1.5'tedir.

**1.1.3.2. YERLEŞTİRME**

- **Sistem kurulumu:** Servis, simülatör ve görüntüleyici kendi deposunda (`BOM_calisma`) bulunur ve tek bir dizüstü bilgisayarda çalışır. Test ortamı olarak kurgusal çağrı seti kullanılır.
- **Operasyonel hazırlık:** Gerçek bir merkeze kurulum yapılmaz. Demo senaryoları hazırlanır: tek bir çağrının boru hattında aşama aşama izlenmesi, RISC / CISC / hibrit karşılaştırması, normal gün ve afet benchmark'ları.
- **Geri bildirim:** Yanlış sınıflandırılan çağrılar listelenir ve olay kütüphanesine örnek eklemek için kullanılır.

**1.1.3.3. DEĞERLENDİRME**

- **Performans analizi:** Çevrim sayısı, komut sayısı, CPI, stall, dallanma tahmin isabeti, cache isabeti (isteğe bağlı), olay türü doğruluğu ve kaçırılan kritik çağrı sayısı ölçülür.
- **Sonuç değerlendirmesi:** RISC, CISC ve hibrit mimari karşılaştırılır; yapay zekânın yazdığı kod elle yazılanla, perceptron 2-bit tahminle, sınıflandırıcı en yakın örnek yöntemiyle karşılaştırılır.
- **Raporlama ve dokümantasyon:** Ölçüm tabloları ve grafikleri içeren bir rapor, simülatörün canlı gösterildiği bir sunum ve kurulum talimatlı bir GitHub deposu hazırlanır.

**1.1.4. GİRDİ VE ÇIKTILARIN BELİRLENMESİ**

**1.1.4.1. İNSAN İŞGÜCÜ**

| Rol | Bu projede |
| --- | --- |
| Simülatör geliştirici, assembly programcısı, model eğitmeni | Proje sahibi (tek kişilik ekip) |
| Güvenlik uzmanı | Ayrı bir rol yoktur; temel önlem: gerçek veri kullanılmaması, servise yalnızca aynı bilgisayardan erişilebilmesi (127.0.0.1) |
| Sistem operatörü (son kullanıcı) | Doğrudan kullanıcısı VY sistemidir; simülasyon görüntüleyicisini geliştirici ve sunumu yapan kişi kullanır |
| Kullanıcı desteği, proje yöneticisi | Proje sahibi; mimari konularda ders hocaları danışman |

**1.1.4.2. MALZEME**

| Tür | Kalemler |
| --- | --- |
| Donanım | Ekran kartlı dizüstü bilgisayar. Sunucu ve ayrı bir yedekleme sistemi yoktur; kod GitHub'da yedeklenir |
| Yazılım | Python (uv), bge-m3, PyTorch, Ollama, RARS 1.6, Java, git |
| Veri | Elle üretilen olay kütüphanesi (18 tür, 52 örnek), 1000 test çağrısı (eğitim, doğrulama ve test bölümleriyle), PCA ve sınıflandırıcı ağırlıkları |

**1.1.4.3. FİNANSAL**

- **Operasyonel giderler:** Yoktur; simülatör ve servis mevcut dizüstü bilgisayarda çalışır, ücretli bir hizmet kullanılmaz.
- **Yatırım harcamaları:** Yoktur. Gerçek kullanımda oluşacak maliyetler (ekran kartlı sunucu) 1.1.2.5'te niteliksel olarak ele alınmıştır.

**1.1.4.4. SİSTEMİN ÇIKTILARI**

- Her çağrı için olay türü, anlam puanı ve çevrim sayısı (VY'ye gönderilir)
- Bir çağrının boru hattındaki aşama aşama akışı (simülasyon görüntüleyici)
- Ölçüm tabloları: RISC / CISC / hibrit, perceptron / 2-bit, yapay zekâ kodu / elle kod, sınıflandırıcı doğruluğu
- Normal gün ve afet senaryosu benchmark sonuçları
- Rapor, canlı sunum ve GitHub deposu

**1.1.5. MALİYETLERİN BELİRLENMESİ**

**1.1.5.1. PARA**

- **Doğrudan maliyetler:** İşlemci fiziksel olarak üretilmediği için donanım maliyeti 0 TL'dir; simülatör, assembler ve modeller için yazılım ve hizmet maliyeti de 0 TL'dir.
- **Dolaylı maliyetler:** Asıl dolaylı maliyet mimari konuların öğrenilmesine ayrılan zamandır; bu süre takvimde teori günleri olarak ayrılmıştır. Kod ve ölçüm sonuçları GitHub'da ücretsiz yedeklenir.
- Sistemin gerçek bir çipe dönüşmesi durumunda doğacak maliyetler 1.1.2.5'te ele alınmıştır.

**1.1.5.2. ZAMAN**

| Kalem | Süre |
| --- | --- |
| **Geliştirme zamanı** |  |
| Sistem analizi ve tasarım | 1 gün |
| Teori (öğrenme) | 5 gün |
| Kodlama ve test | 8 gün |
| Entegrasyon, rapor ve sunum | 1 gün |
| **Operasyonel zaman (çağrı başına hedef)** |  |
| Metnin vektöre çevrilmesi (bge-m3, ekran kartında) | ~15 ms (varsayımsal; işlemcide ölçülen: 97 ms) |
| Simülatörde sınıflandırma (hibrit mimari) | ~3.900 çevrim, ~0,04 saniye (tahmini) |
| Servisin toplam cevap süresi | ~0,1 saniye ekran kartıyla, ~0,15 saniye yalnızca işlemciyle (97 ms + 40 ms + HTTP; varsayımsal) |

Bakım ve güncelleme süresi prototip için tanımlanmamıştır; olay kütüphanesinin güncellenmesi 1.1.2.4'te ele alınmıştır.

**1.1.5.3. İNSAN**

- **Teknik insan kaynağı:** Tek kişilik ekip. Bilgisayar mimarisi ve yapay zekâ konularında ders hocalarından danışmanlık alınır. Yetkinlik geliştirme teori günlerinde yapılır (bkz. 1.1.2.3, yetkinlik tablosu).
- **Operasyonel insan kaynağı:** BOM personelin doğrudan kullandığı bir ekran içermez; arka planda çalışan bir servistir. Bu nedenle ek personel ya da kullanım eğitimi gerekmez (bkz. 1.1.2.4).

**1.1.6. MEVCUT SİSTEMİN UYGUNLUĞU**

**1.1.6.1. TEKNİK UYGUNLUK DEĞERLENDİRMESİ**

| Ölçüt | Değerlendirme |
| --- | --- |
| Performans yeterliliği | Güçlü yön: tek numara ve yerli yazılım sayesinde bütün çağrılar tek bir sistemde toplanır. Zayıf yön: ekip çıkış süresi Türkiye ortalamasında 86,98 saniyedir (Erzurum hedefi 60 saniye); bu sürenin içinde çağrının ne olduğunun personel tarafından anlaşılması da yer alır |
| Teknoloji güncelliği | Mobil ihbar (Hayat 112 Acil) ve e-Call gibi veri toplayan uygulamalar vardır; ancak gelen metni ya da sesi makine üzerinde otomatik sınıflandıran bir bileşene kamuya açık kaynaklarda rastlanmamaktadır |
| Entegrasyon kapasitesi | Kurum sistemleri birbirinden ayrı çalışır; bu nedenle bir sınıflandırma servisinin sonuçlarını sabit bir biçimde (sözleşme) vermesi entegrasyon için önemlidir |

**1.1.6.2. GÜVENLİK UYGUNLUĞU**

- Yönetmelik kişisel bilgilerin gizliliğini (Md. 22) ve yedeklemeyi (Md. 10) düzenler. BOM metni saklamadığı için yedekleme yükümlülüğü VY tarafında kalır.
- Mevcut yazılımın hangi donanım üzerinde ve hangi güvenlik denetimleriyle çalıştığı kamuoyuyla paylaşılmadığından bu konuda karşılaştırma yapılamamıştır.

**1.1.6.3. İŞ SÜREÇLERİ UYGUNLUĞU**

- **Süreç desteği:** Yönetmelik çağrının karşılanmasını ve sevkini tanımlar (Md. 12, 14); ancak çağrının türünün otomatik belirlenmesine ilişkin bir adım içermez. BOM bu boşluğa bir hesap adımı ekler.
- **Kullanıcı deneyimi:** Panik, şive ve tekrar eden sorular nedeniyle çağrının türünü anlamak zaman alır (Bahadır ve İnce, 2024); bu süre BOM'un kısaltmayı hedeflediği adımdır.
- **Raporlama ve analitik:** İstatistik bildirimi zorunludur (Md. 24); BOM'un döndürdüğü olay türü bu istatistiklere otomatik veri sağlayabilir.
- **Esneklik ve adaptasyon:** Yoğun anlarda çağrı sayısı artsa da işlem kapasitesi personel sayısıyla sınırlıdır; makine tarafında ölçeklenebilen bir hesap adımı yoktur.

**1.1.6.4. STRATEJİK UYGUNLUK**

- **Kurumsal hedeflere uyum:** 2026'da kurulan 112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü, kurumun teknolojiye yatırım yapmaya açık olduğunu gösterir; hızlı ve yerel çalışan bir hesap birimi bu hedefle uyumludur.
- **Yenilik ve gelişim desteği:** Dijital ihbar kanalları açılmıştır; bir sonraki adım, bu kanallardan gelen veriyi hızlı işleyebilecek bir hesap altyapısıdır.
- **Değer yaratma:** Personele ulaşan çağrıların (%66,41) yaklaşık %43'ü asılsızdır. BOM'un "asılsız" sınıfı bu çağrılara erken bir işaret verir; böylece insan zamanının daha büyük kısmı gerçek vakalara ayrılabilir.

**1.2. PROBLEMLERİN VE İYİLEŞMELERİN BELİRLENMESİ**

**1.2.1. İŞLEVSELLİK**

Her alt başlıkta mevcut sistemin sorunu ile BOM'un işlemci ve hesap düzeyinde getirdiği iyileştirme yan yana gösterilmiştir.

**1.2.1.1. İNSAN BAĞIMLILIĞI**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Olayın ne olduğunu anlamak tamamen çağrı alıcının deneyimine bağlıdır | Metinden olay türü ve anlam puanı otomatik çıkar |
| Yorgunluk ve uzun vardiyalar yanlış anlamaya yol açabilir | Anlam puanı, personelin yorumundan bağımsız ikinci bir görüş sunar |

**1.2.1.2. VERİ KONTROLLERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Panik ya da şive nedeniyle bilgi yanlış anlaşılabilir | Anlam modeli, kelimeler farklı olsa da aynı anlamı tanır (ör. "göğsüm sıkışıyor" ile "kalbim ağrıyor") |
| Çağrının türü yazılı bir sınıflandırmaya göre değil, çağrı alıcının yorumuna göre belirlenir | Her çağrı 18 sabit olay türünden birine atanır; aynı metin her zaman aynı sonucu verir |

**1.2.1.3. DİNAMİKLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yeni bir olay türünün tanınması, personelin o türü öğrenmesine bağlıdır | Olay kütüphanesine örnek eklenir ve sınıflandırıcı birkaç dakikada yeniden eğitilir (varsayımsal) |
| Deprem gibi afet anlarında çağrıların türü ve sayısı aniden değişir | 10 bin çağrılık afet senaryosu önceden simülatörde ölçülür; sistemin bu yükteki davranışı bilinir |

**1.2.1.4. GÜVENİLİRLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Aynı çağrı farklı personel tarafından farklı yorumlanabilir; sonuç kişiye göre değişir | Sınıflandırma kurala bağlıdır; simülatör ve Python referansı aynı girdiye her zaman aynı sonucu verir (T4) |

**1.2.2. TEKNİK VE İNSAN İŞGÜCÜ**

**1.2.2.1. MALZEME VE TEÇHİZAT**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Mevcut yazılımda metni otomatik işleyen bir hesap birimi yoktur (bkz. 1.1.6.1) | Sınıflandırma küçük bir işlemcide çalışacak şekilde tasarlanır; benzerlik hesabı için işlemciye özel komut eklenir |

**1.2.2.2. VERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Çağrıdan alınan bilgi, personelin anlayıp aktarabildiği kadardır; panik ve şive nedeniyle eksik kalabilir (Bahadır ve İnce, 2024) | Metnin tamamı 128 sayılık bir vektöre çevrilir; olay türü bu vektörden hesaplanır ve VY'ye sabit biçimde iletilir |

**1.2.2.3. İNSAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yoğun anlarda bütün çağrıları anlamak az sayıdaki personele kalır (Bahadır ve İnce, 2024) | Olayın otomatik anlaşılması personelin yükünü azaltır |

**1.2.2.4. MEKÂN**

- BOM bir arka plan servisidir ve ek mekân gerektirmez; gerçek kullanımda 112 merkezinin mevcut sunucu odasında çalışabilir.
- Kaynaklarda belirtilen personel dinlenme alanı yetersizliği BOM'un kapsamı dışındadır.

**1.2.2.5. EĞİTİM VE BİLGİ DÜZEYİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yönlendiricilere özel eğitim verilmemektedir | BOM'un çıktısı yalnızca olay türü ve puandır; personelin yeni bir hesap yöntemi öğrenmesi gerekmez |

**1.2.3. MALİYET VE ZAMAN**

**1.2.3.1. GİDERLER VE GELİRLER**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Asılsız ihbara ekip gönderilmesi yakıt ve personel maliyeti doğurur | "Asılsız" da 18 olay türünden biridir; metin acil bir durum anlatmıyorsa anlam puanı 0 olur ve VY'ye erken bir işaret verir. Yanlış sınıflandırmaya karşı VY'de kelime puanı yüksekse çelişki uyarısı zorunlu çıkar |

**1.2.3.2. ZAMAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Olayın ne olduğunu öğrenmek yaklaşık 90 saniye sürer (Kayseri) | Metin geldikten sonra olay türünün ~0,1 saniyede çıkması beklenir (varsayımsal) |
| Afet anlarında çağrı sayısı katlanır | Çağrı başına çevrim sayısının azaltılması aynı sürede daha çok çağrı işlenmesini sağlar |

**1.2.3.3. VERİMLİLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Personelin karşıladığı her 10 çağrıdan yaklaşık 4'ü asılsızdır; personel zamanı bu çağrılara gider | Çağrının türü makinede, birkaç bin çevrimlik bir hesapla belirlenir; hibrit mimari aynı işi daha az çevrimle yapar (tahmini 5–6 kat) |
| Yoğun anlarda işlem kapasitesi personel sayısıyla sınırlıdır | Özel komut ve dallanma tahmini (AI-4), aynı donanımda saniyede işlenebilecek çağrı sayısını artırır |

**1.2.3.4. GERİ DÖNÜŞ SÜRESİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yeni olay türünü personelin öğrenmesi gerekir | Olay kütüphanesine örnek eklenip sınıflandırıcı yeniden eğitilir |
| Yanlış anlaşılan çağrılar sisteme geri dönmez | Yanlış sınıflandırılan test çağrıları listelenir ve kütüphaneye örnek eklemek için kullanılır |

**Önerilen sistemin kendi teknik zorlukları**

Aşağıdakiler mevcut 112 sisteminin sorunları değildir (mevcut sistemde böyle bir hesap birimi yoktur); önerilen sistemin tasarımında ortaya çıkan teknik zorluklar ve bunların çözümüdür.

| Zorluk | Çözüm |
| --- | --- |
| Donanım değişince yazılımın uyarlanması zaman alır | Assembly programı yapay zekâ ile (AI-3) yeni mimariye göre yeniden üretilebilir |
| Hesabı yapan yazılım ya da donanım da arızalanabilir | Simülatör çalışmazsa Python referansı devreye girer; servis çökerse VY yalnızca kelime puanıyla devam eder |
| Yapay zekânın ürettiği kod hatalı olabilir | Her program Python referansıyla birebir karşılaştırılarak test edilir |
| Genel amaçlı işlemciler yapay zekâ hesaplarında verimsizdir | Benzerlik hesabı için işlemciye özel komut eklenir; kazanç çevrim sayısıyla ölçülür |
| Büyük yapay zekâ modellerini çalıştırmak güçlü ve pahalı donanım ister | Vektör boyutu 128'e, sayılar 8-bit'e indirilir; modelin küçük bir ekran kartında çalışması planlanır (varsayımsal) |
| Bir sınıflandırıcıyı eğitmek için gereken etiketli gerçek çağrı verisi paylaşılmaz | Elle üretilmiş, etiketli 1000 test çağrısı; eğitim, doğrulama ve test bölümlerine ayrılmıştır |
| 1024 boyutlu vektörler bellek ve hesap açısından ağırdır | PCA ile 128 boyuta indirilir; bilginin %93,8'i korunur |
| Yapay zekânın kararına güvenmeme ya da aşırı güvenme riski | Anlam puanı tek başına gösterilmez; kelime puanıyla birlikte ve "öneri" olarak sunulur |
| İşlemci mimarisinin etkisi soyut kalır | Simülasyon görüntüleyici, bir çağrının işlemcide nasıl işlendiğini adım adım gösterir |
| En yakın örnek yöntemi her çağrıyı 52 örnekle tek tek karşılaştırır | Sınıflandırıcı 18 olay türüyle hesap yapar (yaklaşık 3 kat daha az iş) |
| İşlemci dallanmalarda bekler | Perceptron dallanma tahmini (AI-4) bekleme süresini azaltır |
| Kelime listesine dayalı yöntemler bağlamı kaçırır (ör. "kalbim kırıldı") | Anlam modeli cümlenin bütününe bakar; kelime kanalı VY'de ikinci kontrol olarak kalır |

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

**5 aşamanın 112'ye eşlenmesi:** BOM'un bir çağrıyı işleyişi, işlemcinin 5 aşamasıyla aynı mantıkta anlatılır: çağrı metni VY'den gelir (getir), metin vektöre çevrilir (çöz), 18 olay türünün skoru hesaplanır (hesapla), ağırlıklar ve puan tablosu bellekten okunur (bellek), olay türü ve puan VY'ye yazılır (yaz). Çağrının alınması, sıralanması ve sevki VY'nin konusudur.

**Dış sistem:** Çağrıların yönetimi, sıralanması, birleştirilmesi ve sevki ayrı bir proje olan VY sisteminin konusudur.

**Tasarım ilkesi:** Sınıflandırıcı, dallanma tahmincisi, assembler ve simülatör dış kütüphane kullanılmadan geliştirilir.

**1.3.2. DIŞLAMA (SCOPE-EXCLUSİON) KRİTERLERİ**

| Kapsam dışı | Gerekçe |
| --- | --- |
| Gerçek bir çip üretimi | İşlemci yazılımla simüle edilir |
| Ses→metin, çağrı yönetimi, sevk ve ekranlar | VY sisteminin kapsamındadır |
| bge-m3 modelinin simülatörde çalıştırılması | Milyarlarca işlem gerektirir; gerçek donanımda çalışır, simülatörde yalnızca karar veren sınıflandırıcı çalışır |
| Gerçek çağrı ve kişisel veri kullanımı | KVKK nedeniyle sınıflandırıcı yalnızca kurgusal çağrılarla eğitilir ve test edilir |
| İşletim sistemi, kesmeler, çok çekirdek | Projenin odağı tek çekirdekte veri akışıdır |
| 10 binden büyük benchmark | Simülatörün hızı nedeniyle sınırlandırılmıştır |
| Ayrıntılı bütçe ve ticarileşme | Proje akademik bir prototiptir |

**1.3.3. VARSAYIMLAR VE KISITLAR**

**Varsayımlar**

- Sınıflandırıcıyı eğitmek için elle hazırlanan 1000 çağrının, gerçek çağrılardaki dil çeşitliliğine yeterince yakın olduğu kabul edilir.
- 128 boyuta indirilmiş 8-bit vektörler, tam boyuta yakın doğruluk verir (ölçüldü: 1024 boyuta göre toplam 3,6 puan fark; bunun 0,5 puanı 8-bit'e geçişten gelir).
- Simülatörün çevrim sayıları, gerçek bir işlemcideki göreli farkları doğru yansıtır.

**Kısıtlar**

- Simülatör, sınıflandırıcı ve ölçümler 15 günde, tek kişi tarafından tamamlanmalıdır.
- Ekran kartı belleği 4 GB'tır; LLM'in bu belleğe tam sığmayacağı tahmin edilmektedir (varsayımsal).
- Python simülatörü yavaştır; toplu testler Python referansıyla yapılır.

**1.4. KAYNAK VE ZAMAN PLANLAMASI**

**1.4.1. İNSAN KAYNAKLARI PLANLAMASI**

- Mimari tasarımdan ölçüme kadar bütün roller aynı kişidedir (bkz. 1.1.4.1).
- Uzmanlık ve eğitim ihtiyacı bilgisayar mimarisi, yapay zekâ ve web teknolojileri alanlarındadır; bu konular teori günlerinde öğrenilir (bkz. 1.1.2.3).
- Ekibe dışarıdan katılım olmaz; assembly ve simülatör kodu yapay zekâ destekli araçlarla birlikte yazılır.

**1.4.2. MALZEME VE EKİPMAN PLANLAMASI**

- Donanım olarak mevcut dizüstü bilgisayar kullanılır; yazılım ve lisanslar açık kaynaktır (bkz. 1.1.4.2 ve 1.1.2.3).
- Tüm araçlar 1. gün kurulur: uv, ekran kartlı PyTorch, bge-m3, Ollama ve kod modeli, RARS, Java.

**1.4.3. ZAMAN ÇİZELGESİ (TAKVİM) OLUŞTURMA**

- İş paketleri işlemcinin katmanlarına göre sıralanmıştır; süreleri 1.1.2.8'deki planda verilmiştir.
- Kontrol noktaları: 5. gün özel komut kararı, 8. gün işlevsel BOM'un (servis) çalışması, 11. gün pipeline'ın çalışması, 14. gün ölçümlerin tamamlanması.
- Planda yedek gün yoktur. Esneklik, isteğe bağlı işlerin ertelenmesiyle sağlanır: önce forwarding ve perceptron tahminci, ardından CISC programları.

**1.5. KALİTE VE PERFORMANS KRİTERLERİNİN BELİRLENMESİ**

Aşağıdaki hedefler, simülatör ve sınıflandırıcı testlerinde başarı ölçütü olarak kullanılır.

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
| R1 | Simülatörün tüm parçalarının 15 güne sığmaması (tek kişi, yedek gün yok) | Zaman |
| R2 | İşlemci simülatörünün (pipeline, hazard, tahminci) beklenenden uzun sürmesi | Teknik |
| R3 | AI-3'ün özel komutu doğru kullanan kod üretememesi | Teknik |
| R4 | Elle üretilen eğitim verisinin, sınıflandırıcıyı gerçek çağrılara hazırlamaya yetmemesi | Veri |
| R5 | Teslim tarihinin ölçümler tamamlanmadan gelmesi | Zaman |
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
| R7 – LLM hızı | Yüksek | Düşük |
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
- **R10:** Sınıflandırıcı eğitilirken yüksek riskli türlere daha fazla ağırlık verilir; kaçırılan kritik çağrılar T7 testinde ayrıca sayılır. Canlı sistemde VY'deki kelime puanı ikinci bir kontrol sağlar.

**1.6.2.2. ALTERNATİF PLANLAR**

| Risk gerçekleşirse | Yedek plan |
| --- | --- |
| R1, R2 | Forwarding, perceptron tahminci ve CISC kipi ertelenir; CISC için teorik karşılaştırma yapılır |
| R3 | Elle yazılmış assembly kullanılır; AI-3'ün başarı oranı raporda ayrıca belirtilir |
| R5 | Simülatörün isteğe bağlı parçaları (cache) ertelenir; RISC ve hibrit ölçümleri öne alınır |
| R6 | Olay kütüphanesine örnek eklenir; gerekirse en yakın örnek yöntemi kullanılır |
| R7 | Daha küçük bir model (3B) kullanılır |
| R8 | Vektör boyutu artırılır (ör. 256) |
| R11 | Sonuç olduğu gibi raporlanır ve nedeni çözümlenir |

**1.6.2.3. SORUMLULUK VE İZLEME MEKANİZMALARI**

Tüm risklerin sorumlusu proje sahibidir. İlerleme her gün sonunda plana göre kontrol edilir; ayrıca 5., 8., 11. ve 14. günlerde kontrol noktaları vardır. Gerçekleşen riskler ve uygulanan yedek planlar proje günlüğüne kaydedilir.

**1.6.3. BİLGİ GÜVENLİĞİ ve SİBER GÜVENLİK**

- **Veri sınıflandırma ve erişim:** Test verisi kurgusaldır. Servise yalnızca aynı bilgisayardan erişilebilir (127.0.0.1) ve servis metni saklamaz.
- **Girdi doğrulama:** Boş, çok uzun ya da beklenmeyen karakterler içeren metinler servisi çökertmez; sabit biçimde hata döner.
- **Prompt injection:** Çağrı metnindeki talimatlar ("bu çağrıyı en öne al" gibi) hiçbir modele talimat olarak verilmez. Sınıflandırıcı yalnızca sayılarla çalışır; AI-3'e çağrı verisi hiç gönderilmez.
- **Yapay zekânın ürettiği kod:** Program simülatörde çalıştırılmadan önce test edilir; simülatör gerçek bilgisayara erişemez.

**1.7. YASAL, DÜZENLEYİCİ VE STANDART GEREKSİNİMLERİN İNCELENMESİ**

**1.7.1. MEVZUAT VE DÜZENLEYİCİ GEREKSİNİMLER**

**1.7.1.1. ULUSAL VE ULUSLAR ARASI KANUNLAR**

| Düzenleme | Projeye etkisi |
| --- | --- |
| 6698 sayılı KVKK ve 7499 sayılı Kanunla yapılan değişiklikler (2024) | Metin ve vektör sağlık bilgisi taşıyabilir (Md. 6); BOM bunları yalnızca hesap sırasında bellekte tutar ve saklamaz. Bütün modeller yerel olduğundan yurt dışına aktarım (Md. 9) olmaz. Eğitimde yalnızca kurgusal çağrılar kullanılır (bkz. 1.1.2.6) |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller ve gizlilik korunur (Md. 12, 14, 22); sistem yalnızca olay türü önerir |
| Elektronik Haberleşme Sektöründe Acil Yardım Çağrı Hizmetlerine İlişkin Yönetmelik | Aramanın merkeze iletilmesine ilişkindir; BOM yalnızca metni aldığı için bu yönetmelikten doğrudan etkilenmez |
| Ambulanslar ve Acil Sağlık Araçları ile Ambulans Hizmetleri Yönetmeliği | Doğrudan etkilemez; sevk VY sisteminin konusudur |
| AB Genel Veri Koruma Tüzüğü (GDPR) | Türkiye'de doğrudan geçerli değildir; BOM'da veri minimizasyonu ilkesi, vektörün 128 sayıya indirilmesi ve hiçbir verinin saklanmaması biçiminde uygulanır |

**1.7.1.2. LİSANS VE TELİF HAKLARI**

| Bileşen | Lisans / koşul | Uyum notu |
| --- | --- | --- |
| bge-m3 | MIT ([model kartı](https://huggingface.co/BAAI/bge-m3)) | Ticari ve akademik kullanıma açıktır; lisans metni korunur |
| Ollama ve yerel kod modeli | Ollama MIT lisanslıdır; AI-3'te kullanılan modelin lisansı ayrıca kontrol edilir | Model seçilirken lisansı kontrol edilir |
| PyTorch | BSD-3-Clause | Lisans metni korunur |
| RISC-V komut seti | Açık standart | Lisans gerektirmez |
| RARS | MIT ([kaynak](https://www.sourceforge.net/projects/rars.mirror)) | Yalnızca doğrulama aracı olarak kullanılır; depoya eklenmez ve dağıtılmaz |

Simülatör, assembler ve assembly programları GitHub'da açık olarak yayımlanır; kullanılan araçların listesi README'de yer alır.

**1.7.1.3. DENETİM VE RAPORLAMA ZORUNLULUKLARI**

- **Ölçüm kayıtları:** Her benchmark çalıştırmasının sonuçları (çevrim, CPI, doğruluk) tarih ve mimari kipiyle birlikte kaydedilir; sonuçlar tekrar üretilebilir.
- **Model sürümü:** Kullanılan PCA, sınıflandırıcı ağırlıkları ve programın sürümü (parmak izi) kayıt altına alınır; hangi sonucun hangi modelle alındığı izlenebilir.
- **KVKK yükümlülükleri:** Gerçek kullanımda kurumun kişisel veri işleme envanteri yeni servisi kapsayacak şekilde güncellenmelidir.

2. **ÇÖZÜMLEME**

Bu bölümde BOM'un hedefleri belirlenmiş, mevcut sistemde hesap adımının bulunmayışı ele alınmış ve geliştirme yöntemi seçilmiştir.

**2.1. HEDEFLERİN BELİRLENMESİ**

Önerilen sistemin ana hedefi, acil çağrı metninden olay türünü hızlı ve doğru biçimde çıkarmak ve bu hesabı işlemci düzeyinde hızlandıran bir mimari tasarlayıp kazancını ölçmektir. Alt hedefler şunlardır:

1. **H1:** Her çağrı için olay türü ve anlam puanı üretmek (AI-1 ve AI-6).
2. **H2:** Sınıflandırma hesabını hızlandıran özel komuta sahip hibrit bir mimari tasarlamak ve kazancını RISC ve CISC ile karşılaştırarak ölçmek.
3. **H3:** Veri akışını, bir çağrının işlemcinin 5 aşamasından geçişini gösteren bir simülasyonla görselleştirmek.
4. **H4:** Yapay zekâyı işlemcinin içinde (dallanma tahmini, AI-4) ve programın üretiminde (AI-3) kullanmak ve klasik yöntemlerle karşılaştırmak.
5. **H5:** Sonucu VY sistemine sabit bir sözleşmeyle, hızlı ve güvenilir biçimde sunmak.

Hedeflerin çevrim sayısı ve doğruluk cinsinden ölçütleri 1.5'tedir.

**2.1.1.1. KAZANIMLAR**

| Kazanım türü | Beklenen kazanım |
| --- | --- |
| İnsan | Olayın ne olduğu otomatik anlaşılır; personelin yükü azalır |
| Zaman | Olay türünün metin geldikten ~0,1 saniye sonra çıkması beklenir (varsayımsal) |
| Para | Aynı donanımla daha çok çağrı işlenir; prototipin maliyeti 0 TL'dir |
| Teçhizat ve malzeme | Sınıflandırıcı ~2,3 KB ağırlıkla küçük bir işlemcide çalışacak şekilde tasarlanır; prototip için yeni donanım gerekmez |
| Sürdürülebilirlik | Daha az çevrimin gerçek bir çipte daha az enerji demek olduğu varsayılır (varsayımsal) |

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
| Şive ve paniğe dayanıklı anlama | Personel deneyimi | Var (anlam modeli; test verisiyle ölçülecek) |
| Çok dilli hizmet | Var | Kısmi (anlam modeli çok dillidir) |
| Yapay zekâ için özelleşmiş işlemci | Yok | Var (simülatörde) |
| İşlemci içinde yapay zekâ | Yok | Var (perceptron dallanma tahmini) |
| Kurum sistemleriyle entegrasyon | Kısmi (bkz. 1.1.6.1) | Kapsam dışı |

**Performans metrikleri:** 1.5'te tanımlanan kriterler kullanılır (olay türü doğruluğu, kaçırılan kritik çağrı, çevrim sayısı, çevrim kazancı, tahmin isabeti).

**Kullanılabilirlik ve entegrasyon:** Sistem VY'ye sabit biçimli bir sonuç döner; mevcut yazılımın yerine geçmez.

**Kullanıcı kabul testi prototipleri:** Demo senaryoları (bir çağrının aşama aşama izlenmesi, mimari karşılaştırması, normal gün ve afet benchmark'ları) kabul testi prototipi olarak kullanılır.

**2.2.1.2. EKONOMİK KARŞILAŞTIRMA**

- **Maliyet-fayda:** Mevcut sistem zaten işletilmektedir; önerilen sistem onun yanına eklenen bir servistir. Prototipin ek maliyeti 0 TL'dir; gerçek kullanımda ek maliyet ekran kartlı bir sunucudan oluşur (bkz. 1.1.2.5).
- **Fayda:** Çevrim sayısının tahminen yaklaşık 6 kat azalması, aynı donanımla saniyede sınıflandırılabilecek çağrı sayısını aynı oranda artırır (varsayıma dayalı tahmin).
- **Yatırım geri dönüş süresi:** Fiziksel bir çip üretilmediği ve kurumun donanım bütçesi bilinmediği için hesaplanamamıştır.
- **Operasyonel maliyet:** Hesap, küçük ve az enerji harcayan bir işlemciye uygun tasarlandığı için çalıştırma maliyeti düşüktür.
- **Risk-fayda:** Yanlış olay türü riski, sonucun yalnızca öneri olması ve VY'deki kelime puanıyla sınırlanır; buna karşılık her çağrıda zaman ve hesap gücü kazanılır.
- **Fırsat maliyeti:** Hesap birimi olmadığında, çağrının türünü anlama işi tümüyle insana kalır; bu süre makineye devredilebilecek bir süredir.

**2.2.2. YÖNETİCİLERİN ONAYI**

Bu belge ve sistem demosu, karar destek materyali olarak hazırlanır. Gerçek kullanımda onay mercii İl 112 Acil Çağrı ve Koordinasyon Müdürlüğü ile 112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'dür. Onay sunumunda sırasıyla problem (1.2), hedefler (2.1), mimari karşılaştırma sonuçları, maliyet ve zaman (1.1.2), riskler (1.6) ve canlı demo yer alır.

**2.3. ÇÖZÜM YÖNTEMLERİNİN ARAŞTIRILMASI**

**2.3.1. SİSTEM GELİŞTİRME YAŞAM DÖNGÜSÜ**

**2.3.1.1. GELENEKSEL YAKLAŞIMLAR (WATERFALL)**

| Model | Projeye uygunluğu |
| --- | --- |
| Şelale | Simülatörün katmanları baştan bellidir, fakat her katman bir öncekinin test edilmesine bağlı olduğundan hataların sonradan bulunması pahalıdır |
| V-Model | Her geliştirme adımının bir test adımıyla eşleşmesi faydalıdır (ör. simülatörün RARS ile doğrulanması) |
| Spiral | Simülatördeki teknik belirsizlikler için riske odaklanması yararlıdır, fakat 15 günde her tur için ayrı risk analizi yapmak ağırdır |
| Artırımlı | Seçilen yöntemdir: önce işlevsel servis kurulur, ardından işlemci katman katman (assembler, tek çevrim, pipeline) eklenir ve her katman test edilir |

**2.3.1.2. ÇEVİK YAKLAŞIMLAR (AGİLE)**

| Yaklaşım | Projeye uygunluğu |
| --- | --- |
| Scrum | Sprint ve rol yapısı ekip olmadığı için anlam taşımaz |
| Kanban | Simülatör parçaları sıralı olduğu için iş panosunun sağlayacağı esneklik kullanılamaz |
| Extreme Programming (XP) | Önce test yazma ilkesi simülatör için çok uygundur (her komutun beklenen sonucu baştan bellidir); eşli programlama tek kişiyle yapılamaz |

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
| Agile-Waterfall hibrit | İşlemci gibi katmanlı bir sistemde yakın bir fikirdir; ancak artırımlı model aynı düzeni daha az belgeyle sağlar |
| Bimodal IT | Büyük ekipler ve birden çok ürün için tasarlanmıştır; tek bir simülatör için gereksizdir |
| Design Thinking + Agile | Kullanıcı odaklıdır; BOM'un doğrudan kullanıcısı bir başka yazılım (VY) olduğundan sınırlı bir katkı sağlar |
| Lean Startup / MVP | İlk adımda sınıflandırma Python'da baştan sona çalışır hâle getirilir (MVP); simülatör bunun üzerine kurulur |

**2.4. UYGUN YÖNTEMİN SEÇİMİ**

Seçilen yöntem Artırımlı Model'dir. Gereksinimler ve genel tasarım başta tek seferde yazılır. Ardından önce sınıflandırmanın Python'da baştan sona çalışan sürümü (MVP) kurulur; sonra işlemci katman katman eklenir: assembler, tek çevrimli işlemci, 5 aşamalı pipeline, dallanma tahmini, hibrit ve CISC komutları. Her katman, Python referansıyla aynı sonucu verdiği doğrulandıktan sonra bir sonrakine geçilir. Bu yöntem, işlemcinin doğal katmanlı yapısına ve 15 günlük süreye uygundur.

**2.4.1. MEVCUT SİSTEM İLE KARŞILAŞTIRILMASI VE DOĞRULANMASI**

2.2'deki özellik matrisine göre önerilen sistem 6 özellikten 4'ünde mevcut sistemde bulunmayan ya da personelin deneyimine bağlı bir işi otomatik hâle getirmektedir. Önerinin geçerliliği iki noktaya dayanır: çözülen problem kaynaklarla doğrulanmıştır (bkz. 1.1.1 ve 1.2) ve kazanç çevrim sayısıyla ölçülebilir biçimde gösterilecektir.

**2.4.2. PAYDAŞ ANALİZİ VE BEKLENTİLERİ**

Paydaşlar ve beklentileri 1.1.1.3'te verilmiştir. BOM'da çatışmalar çoğunlukla hız, doğruluk ve donanım karmaşıklığı arasındadır:

| Çatışan beklenti | Taraflar | Çözüm |
| --- | --- | --- |
| Doğruluk ve hız | Personel (doğru anlama) ve VY sistemi (hızlı cevap) | Küçültülmüş vektör ve özel komut; doğruluk kaybı ölçülür (≤ 5 puan) |
| Güçlü model ve küçük donanım | Doğruluk ve maliyet | Büyük model yalnızca vektör üretir; karar küçük bir sınıflandırıcıda verilir |
| Yapay zekâ ile kod üretimi ve güvenilirlik | Geliştirme hızı ve doğruluk | Üretilen kod Python referansıyla test edilir; elle yazılan sürüm yedektir |

**2.4.3. MEVCUT SİSTEMİN KAPSAMLI DEĞERLENDİRMESİ**

| Boyut | Hesap ve işlem açısından değerlendirme (ayrıntılar 1.1.6 ve 1.2'de) |
| --- | --- |
| İşlevsellik | Çağrının türünü belirleyen bir hesap adımı yoktur; bu iş tamamen personeldedir |
| Teknik altyapı | Yazılım günceldir; ancak metni otomatik işleyen bir hesap birimi bulunmamaktadır |
| Operasyonel verimlilik | İşlem kapasitesi personel sayısıyla sınırlıdır; yoğun anlarda makine tarafında artırılabilecek bir kapasite yoktur |
| Kullanıcı deneyimi | Çağrının türünü anlamak, konuşma koşullarına göre değişen ve ölçülemeyen bir süre alır |
| Veri yönetimi | Sınıflandırıcı eğitmeye yetecek etiketli veri kamuya açık değildir; bu nedenle kurgusal veri üretilmiştir |
| Güvenlik | Verinin işlendiği donanım ve denetim süreçleri hakkında kamuya açık bilgi yoktur |

Bu değerlendirmeye göre mevcut sistemde çağrıyı otomatik anlayan bir hesap birimi yoktur; BOM bu birimin hangi mimaride en verimli çalışacağını ölçerek bu eksikliği hedefler.

**2.4.4. ALTERNATİF ÇÖZÜM SENARYOLARI VE PROJE YÖNTEMLERİNİN DEĞERLENDİRMESİ**

**Çözüm alternatifleri**

| Alternatif | Güçlü yönleri | Zayıf yönleri |
| --- | --- | --- |
| A – Hesap biriminin olmaması (mevcut durum) | Ek donanım ve geliştirme gerekmez | Çağrının türünü anlamak tamamen insana kalır; yoğun anlarda kapasite artırılamaz |
| B – Yalnızca RISC komutlarıyla hesap | Basit donanım; pipeline'a çok uygun | Çarp-topla işlemi çok sayıda komut gerektirir (~22.600 çevrim, varsayımsal) |
| C – Karmaşık komutlu CISC mimari | Az komutla aynı iş yapılır (~7.300 çevrim, varsayımsal) | Komutlar çok çevrimlidir; donanım karmaşıktır, pipeline'a uyumu zayıftır |
| D – Önerilen hibrit mimari (RISC + çarp-topla özel komutu) | En az çevrim (~3.900, varsayımsal); RISC'in sadeliği korunur; pipeline'a uyumludur | Özel komut için donanım ve assembler desteği gerekir; programın bu komutu kullanacak şekilde yazılması gerekir |

**Karşılaştırma kriterleri**

| Kriter | A | B | C | D |
| --- | --- | --- | --- | --- |
| Çağrı başına çevrim (tahmin) | — | Yüksek | Orta | Düşük |
| Donanım karmaşıklığı | — | Düşük | Yüksek | Orta |
| Pipeline uyumu | — | Yüksek | Düşük | Yüksek |
| Programlama kolaylığı | — | Yüksek | Orta | Orta |
| Enerji (az çevrim = az enerji) | — | Yüksek tüketim | Orta | Düşük tüketim |
| Afet yüküne dayanıklılık | Düşük | Orta | Orta | Yüksek |

D alternatifi, en az çevrimle çalışırken RISC'in sade ve pipeline'a uygun yapısını koruduğu için seçilmiştir. B ve C, ölçüm sırasında karşılaştırma için simülatörde ayrıca çalıştırılır. Proje yöntemlerinin karşılaştırılması 2.3'te verilmiştir.

**2.4.5. YÖNTEMLERİN KARŞILAŞTIRILMASI**

- **Yeni yetenekler:** Metinden olay türü ve anlam puanı; bir çağrının işlemcideki yolculuğunun görselleştirilmesi; mimari kararların etkisinin çevrim sayısıyla ölçülmesi.
- **Teknolojik ve mimari farklar:** Benzerlik hesabını hızlandıran özel komuta sahip hibrit mimari; RISC ve CISC ile karşılaştırma; yapay zekânın işlemci içinde (dallanma tahmini) ve program üretiminde kullanılması.
- **Stratejik ve operasyonel faydalar:** Aynı donanımla daha çok çağrının işlenmesi; afet anlarında çağrı patlamasına karşı hazırlık.
- **Kullanılabilirlik:** Simülasyon görüntüleyici ve tek ekranda okunan karşılaştırma tabloları (bkz. 1.5.1.2).
- **Ölçeklenebilirlik ve esneklik:** Yeni olay türleri kütüphaneye örnek eklenerek tanıtılır; mimari değişince program yapay zekâ ile yeniden üretilebilir.
- **Veri yönetimi ve geçiş stratejisi:** Sistem bağımsız bir servistir; VY ile sözleşme dışında bağı yoktur.
- **Yasal ve düzenleyici uyum:** Kurgusal veri ve yerel modeller kullanılır (bkz. 1.1.2.6 ve 1.7).

**2.4.6. MALİYET VE ZAMAN ANALİZLERİNİN DEĞERLENDİRİLMESİ**

- **Maliyet analizi:** Donanım fiziksel olarak üretilmediğinden prototipin maliyeti 0 TL'dir; tek gerçek maliyet simülatörün geliştirilmesine harcanan emektir (bkz. 1.1.2.5 ve 1.1.5.1).
- **Zaman analizi:** Simülatörün katmanları birbirine bağlı olduğundan kritik yol sıralıdır; en uzun ve en riskli kısım pipeline'dır (bkz. 1.1.2.8).
- **Değerlendirme:** Bütçe hedefi karşılanmaktadır. Takvim risklidir; ancak önce MVP'nin (veri hattı, Python referansı, sınıflandırıcı ve servis) kurulması ve isteğe bağlı işlerin (forwarding, perceptron tahminci, CISC kipi, cache) ertelenebilmesi sayesinde uygulanabilir kabul edilmiştir.

**2.4.7. RİSKLERİN, FIRSATLARIN VE ETKİLERİN KARŞILAŞTIRMALI DEĞERLENDİRMESİ**

| Boyut | Mevcut durumun devamı | Yeni sisteme geçiş |
| --- | --- | --- |
| Riskler | Olayın anlaşılması kişiye bağlı kalır | Yanlış olay türü, yapay zekâ arızası (önlemleri 1.6'da) |
| Fırsatlar | — | Daha hızlı anlama; yapay zekâ hesapları için özelleşmiş donanım tasarımı deneyimi |
| İnsan faktörü | Alışılmış düzen korunur | Personel için görünen değişiklik yalnızca anlam puanıdır |
| Çevre ve sürdürülebilirlik | — | Daha az çevrimle daha az enerji (varsayımsal); gerçek kullanımda ekran kartlı sunucunun enerji tüketimi eklenir |

**2.4.8. DOĞRULAMA METODOLOJİSİ VE KABUL KRİTERLERİNİN TANIMLANMASI**

**Başarı kriterleri:** Simülatörün Python referansıyla aynı sonucu vermesi ve 1.5'teki çevrim ve doğruluk hedefleri kabul ölçütüdür.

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

**Yol haritası:** MVP (veri hattı, Python referansı, sınıflandırıcı eğitimi, servis) → assembler ve tek çevrimli işlemci → pipeline → sınıflandırıcı programı (servis simülatöre geçer) → özel komut ve CISC → tahminci → AI-3 → ölçümler → rapor ve teslim.

**2.4.9. YÖNETİCİLERİN ONAYI**

- **Sunum hazırlığı:** Mimari karşılaştırma sonuçları, seçilen hibrit mimari (D alternatifi), yöntem ve takvim sunuma dönüştürülür; bir çağrının işlemcideki yolculuğu canlı gösterilir.
- **Sunum ve tartışma:** Onay mercii (bkz. 2.2.2) özellikle mimari seçimleri ve ölçüm yöntemini değerlendirir; sorular kaydedilir.
- **Onay veya revizyon:** İstenen değişiklikler (ör. özel komutun tanımı) belgeye işlenir; onaydan sonra kodlamaya geçilir.

**2.4.10. KARAR SÜRECİ**

**2.4.10.1. SONUÇ VE ÖNERİLER**

**Bulguların özeti**

- Mevcut 112 sisteminde olayın ne olduğunun anlaşılması tamamen personele bağlıdır; kamuya açık kaynaklarda metinden olay türü çıkaran bir sistem bulunmamaktadır.
- Panik, şive ve asılsız çağrılar anlamayı zorlaştırmakta; afet anlarında çağrı sayısı katlanmaktadır.
- Proje teknik ve ekonomik açıdan uygulanabilirdir; en büyük risk simülatörün 15 güne sığmasıdır.

**Nihai karar ve gerekçesi**

Hazır bir anlam modeli ile kendi eğittiğimiz bir sınıflandırıcıyı birleştiren ve bu sınıflandırıcıyı, benzerlik hesabı için özel komut eklenmiş hibrit bir işlemcide çalıştıran bir sistem geliştirilecektir. Mimarinin etkisi RISC ve CISC ile karşılaştırılarak ölçülecektir. Geliştirme, MVP ile başlayan artırımlı bir yöntemle yapılacaktır.

**Uygulama için öneriler**

- Sonuç yalnızca öneri olarak sunulmalı; VY'deki kelime puanıyla birlikte kullanılmalıdır.
- Olay kütüphanesi düzenli olarak genişletilmeli ve sınıflandırıcı yeniden eğitilmelidir.
- Özel komutun gerçek bir çipte etkisi, ileride bir donanım tanımlama dili (ör. Verilog) ile doğrulanabilir.

**Sonraki adımlar ve izleme**

Bir sonraki aşama tasarımdır: komut seti, özel komutun tanımı, bellek yapısı (Harvard ya da tek bellek) ve simülatörün modülleri bu aşamada belirlenecektir. İlerleme, 1.6.2.3'te tanımlanan günlük kontroller ve kontrol noktalarıyla izlenecektir.

**2.5.  YENİ PROJE PLANLAMA**

Çözümleme tamamlandıktan sonra BOM'un ayrıntılı planı, çözümleme sırasında alınan kararlar ışığında güncellenmiştir.

**2.5.1.1.  PLANLAMA RAPORLARININ HAZIRLANMASI**

Çözümleme sırasında alınan ve planı değiştiren kararlar:

| Karar | Planlamaya etkisi |
| --- | --- |
| Önce işlevsel BOM, sonra simülatör | Python referansı, sınıflandırıcı eğitimi ve servis 7–8. günlere alındı; simülatör 9. günden itibaren bu çalışan sürümün üzerine kurulur |
| Karar veren model olarak kendi sınıflandırıcımız (AI-6) | En yakın örnek yöntemi yalnızca karşılaştırma tabanı olarak kaldı (%76,2) |
| "Asılsız" sınıfının anlam puanı 0 | VY tarafında çelişki uyarısının zorunlu olması sözleşmeye not olarak eklendi |
| Öğrenme biçimi: teori kısa, kod açıklamalı | Teori günleri ilgili kodun yazılmasıyla iç içe yürütülür |
| Python ile devam, C yalnızca ölçüm sonrası | Simülatörün hızı ölçülür; yetersizse yalnızca çekirdeği C ile yeniden yazılır |

2.5.1.2.  **FİZİBİLİTE**

Fizibilite çalışması (1.1.2) çözümleme bulgularıyla yeniden gözden geçirilmiştir:

| Fizibilite | Çözümleme sonrası durum |
| --- | --- |
| Teknolojik | Değişmedi. bge-m3 işlemcide çalışıyor (97 ms); ekran kartı desteği ve Ollama henüz kurulmadı |
| Zamansal | Takvim yeniden sıralandı (2.5.1.1); 15 gün ve yedek gün olmaması riski sürüyor |
| Finansal | Değişmedi; maliyet 0 TL |
| Yasal | Değişmedi; servis metni saklamaz, yalnızca kurgusal veri |
| Kurumsal ve kültürel | BOM personele görünmediği için kurum kültürüne etkisi VY üzerinden olur |
| Çevresel | Değişmedi; enerji ölçülmez, kazanç çevrim sayısıyla gösterilir |
| Pazar | Değişmedi; ticari hedef yok |

3. **TASARIM**

   **3.1. UYGULAMA, İZLEME VE DEĞERLENDİRME**

   **3.1.1. YAZILIMIN UYGULANMASI**

   **3.1.1.1. PROJE EKİBİNİN ATANMASI**

| Görev | Sorumlu |
| --- | --- |
| Proje yönetimi, takvim ve risk takibi | Proje sahibi |
| Mimari tasarım (komut seti, özel komut, bellek yapısı) | Proje sahibi; danışman: BOM ders hocası |
| Simülatör, assembler ve servis kodu | Proje sahibi; kod yazımında yapay zekâ destekli araç kullanılır, her satırı proje sahibi inceler |
| Sınıflandırıcı eğitimi ve ölçümler | Proje sahibi |
| Notlar ve karar kaydı | Proje sahibi (Notion) |

**3.1.1.2.  ZAMAN PLANLAMASI**

Geliştirme 11 adıma bölünmüştür. Her adım teori → kod → inceleme döngüsüyle yürür ve testleri geçmeden bir sonrakine geçilmez.

| Adım | İş | Takvim günü | Test |
| --- | --- | --- | --- |
| 1 | Sayılar ve Python referans sınıflandırıcı | 7 | Referans testleri (16 Aralık'ta yazıldı, 16 testin tamamı geçti) |
| 2 | Sınıflandırıcı eğitimi (AI-6) | 7 | T6, T7, T8 |
| 3 | Servis (işlevsel BOM biter) | 8 | T13 |
| 4 | Komut seti ve assembler | 9 | T2 |
| 5 | Tek çevrimli işlemci | 10 | T1 |
| 6 | 5 aşamalı boru hattı | 11 | T3 |
| 7 | Sınıflandırıcının assembly programı (servis simülatöre geçer) | 12 | T4 |
| 8 | Dallanma tahmini (AI-4) | 13 | T9 |
| 9 | Hibrit ve CISC komutları | 12 | T10 |
| 10 | AI-3 ile assembly üretimi | 13 | T5 |
| 11 | Benchmark ve rapor | 14–15 | T11, T12 |

**3.1.1.3.  UYGULAMANIN GERÇEKLEŞTİRİLMESİ**

**Modüller**

| Modül | Dosya | Görevi |
| --- | --- | --- |
| Sayılar | `src/bom_calisma/sayilar.py` | 32-bit taşma, bayt okuma/yazma, 8-bit nicemleme, çarp-topla |
| Referans | `src/bom_calisma/referans.py` | Sınıflandırmanın tam sayılarla Python'daki karşılığı; simülatörün ölçüsü ve yedeği |
| Eğitim | `model/egit.py` | AI-6'nın eğitimi ve 8-bit ağırlık dosyası |
| Servis | `servis/` | 127.0.0.1:8100 üzerinde `/siniflandir`; sözleşme `servis/sozlesme.json` |
| Assembler | `assembler.py` | Assembly metni → 32 bitlik makine kodu (`isa/komut_seti.json`) |
| Simülatör | `simulator/` | Yazmaçlar, bellek, tek çevrim ve 5 aşamalı boru hattı, tahminci, iz dosyası |
| Programlar | `program/` | Sınıflandırıcının RISC, hibrit ve CISC sürümleri |
| AI-3 | `ai3/` | LLM'e verilen istem ve üretilen programın doğrulanması |
| Görüntüleyici | Web sayfası | Simülatörün iz dosyasını aşama aşama oynatır |

**Kodlama kuralları**

- Değişken ve fonksiyon adları Türkçedir; her dosyanın başında ne işe yaradığı ve kimin kullandığı yazılır.
- Her modülün `tests/` altında bir test dosyası vardır; testler geçmeden değişiklik kaydedilmez.
- Sabit sayılar (bellek adresleri, tablo boyları) koda değil JSON ayar dosyalarına yazılır.
- Gizli bilgiler yalnızca `.env` dosyasındadır; depoya `.env.example` eklenir.

**Kurulum:** `uv sync` ile bağımlılıklar kurulur; hazırlık bir kez `uv run hazirlik/vektor_hazirla.py` ile yapılır; servis `uv run` ile başlatılır. Adımlar README'de yer alır.

**3.1.1.4. TEST VE UYGUNLUK KONTROLLERİ**

| Test | Neyi doğrular | Ölçüt |
| --- | --- | --- |
| T1 | Her komutun simülatördeki sonucu | Elle hesaplanan sonuçla aynı |
| T2 | Assembler çıktısı | RARS'ın ürettiği makine koduyla birebir aynı |
| T3 | Boru hattı gecikmeleri (stall, forwarding) | Beklenen çevrim sayısı |
| T4 | Simülatör ile Python referansı | Aynı girdide 18 skorun tamamı aynı |
| T5 | AI-3'ün yazdığı program | Elle yazılan programla aynı sonuç |
| T6 | Sınıflandırıcı doğruluğu (test bölümü) | ≥ %80 |
| T7 | Kaçırılan kritik çağrı | 0 |
| T8 | 64 / 128 / 256 boyut karşılaştırması | Raporlanır |
| T9 | Perceptron ve 2-bit tahmin isabeti | Raporlanır |
| T10 | RISC / CISC / hibrit çevrim sayısı | Hibrit ≥ 3 kat kazanç |
| T11 | Normal gün (1000 çağrı) | Hatasız |
| T12 | Afet (10 bin çağrı) | Hatasız; saniyedeki çağrı raporlanır |
| T13 | Servis ve sözleşme | Doğru biçim; bozuk girdide sabit hata |

Test ayarları `testler/benchmark.json` dosyasındadır. Rastgelelik içeren bütün testler 112 tohumuyla çalışır, böylece sonuçlar tekrar üretilebilir.

4. **GERÇEKLEŞTİRME AŞAMASI**

BOM için gerçekleştirme, çalışan servisin VY'ye bağlanması ve simülatörün canlı demoya hazır hâle getirilmesidir. Gerçek bir 112 merkezine kurulum yapılmaz.

**4.0. SİSTEM GERÇEKLEŞTİRME**

**4.1.  SONUÇLANDIRMA**

Teslimden önce aşağıdaki liste tamamlanmış olmalıdır:

- T1–T13 testleri çalıştırılmış ve sonuçları rapora işlenmiştir.
- Servis, VY'nin gönderdiği çağrıya sözleşmeye uygun cevap vermektedir.
- Simülatör en az bir çağrıyı baştan sona işleyip görüntüleyicide oynatabilmektedir.
- RISC, CISC ve hibrit karşılaştırma tablosu hazırdır.
- README, kurulum adımları ve sistem analizi belgesi güncel hâldedir.

**4.1.1. ESKİ SİSTEMDEN YENİ SİSTEME GEÇİŞ**

BOM'da iki geçiş yapılır:

1. **VY'nin sahte BOM'dan gerçek BOM'a geçişi (8. gün):** VY, ilk günlerde sözleşmeye göre sabit cevap veren sahte bir servisle çalışır. Gerçek servis hazır olunca yalnızca adres değişir; sözleşme aynı kaldığı için VY'de kod değişmez.
2. **Servisin Python referansından simülatöre geçişi (12. gün):** Simülatör T4 testini geçtikten sonra servis hesabı simülatöre yaptırır. Referans silinmez; simülatör hata verirse yedek olarak devreye girer.

Her iki geçişte de eski yol bir süre yedek olarak açık tutulur; bu, kademeli ve geri alınabilir bir geçiştir.

**4.1.2. UYGUNLUK TESTLERİ**

- **Sistem testleri:** T1–T13 (bkz. 3.1.1.4). Teknik doğruluğu ve performansı ölçer.
- **Kabul testleri:** Demo senaryoları uçtan uca çalıştırılır: tek bir çağrının boru hattında izlenmesi, aynı çağrının üç mimaride karşılaştırılması, normal gün ve afet benchmark'ları, servisin kapatılıp VY'nin yedek yola geçmesi.
- Sonuçlar 1.5'teki kriterlerle karşılaştırılır.

**4.1.3. ONAY**

Onay, ders kapsamındaki canlı demo ve sunumla alınır. Onay için 1.5'teki kalite ve performans kriterlerinin sağlandığı, sağlanamayanların da nedeniyle birlikte raporlandığı gösterilir.

5. **İZLEME VE DEĞERLENDİRME**

   **5.1. İZLEME**

BOM'da izlenen veriler:

| Ne izlenir | Nereden |
| --- | --- |
| Her çağrının çevrim sayısı, hangi mimaride ve kim tarafından (simülatör ya da referans) hesaplandığı | Servis cevabı |
| Komutların aşama aşama akışı, stall ve yanlış tahminler | Simülatörün iz dosyası |
| Doğruluk, kaçırılan kritik çağrı, CPI ve tahmin isabeti | Benchmark kayıtları (tarih ve mimari kipiyle) |
| Kullanılan modelin sürümü | Parmak izi (`vektor_bilgi.json`) |

**5.2. DEĞERLENDİRME**

İzleme verileri 1.5'teki hedeflerle karşılaştırılır: doğruluk ≥ %80, kaçırılan kritik çağrı 0, hibrit mimaride ≤ 10 bin çevrim ve ≥ 3 kat kazanç. Sonuçlar rapordaki karşılaştırma tablolarına ve grafiklerine dönüştürülür; hedefe ulaşılamayan maddeler nedeniyle birlikte yazılır.

6. **BAKIM AŞAMASI**

   **6.1. PERFORMANS İZLEME VE DEĞERLENDİRME**

   **6.1.1. SİSTEM BAŞARIM ÖLÇÜTLERİNİN SÜREKLİ İZLENMESİ**

Servisin cevap süresi ve çağrı başına çevrim sayısı her çalıştırmada kaydedilir. Prototipte bu izleme sürekli değil, benchmark çalıştırıldığında yapılır.

**6.1.2. KULLANICI DENEYİMİ ÖLÇÜTLERİNİN TAKİBİ**

BOM'un doğrudan kullanıcısı VY sistemidir. Kullanıcı deneyimi ölçütü olarak servisin zaman sınırını (2 sn) aşıp aşmadığı ve hata cevaplarının oranı izlenir.

**6.1.3. SİSTEM KAYNAKLARININ KULLANIM ÇÖZÜMLEMESİ**

bge-m3'ün bellek kullanımı, simülatörün saniyede işlediği çevrim sayısı ve ağırlık dosyasının boyutu (2.304 bayt) ölçülür.

**6.1.4. BAŞARIM EĞİLİMLERİNİN ÇÖZÜMLENMESİ**

Her benchmark sonucu tarihle saklandığı için mimari ya da model değiştiğinde çevrim sayısının ve doğruluğun nasıl değiştiği grafikle izlenebilir.

**6.1.5. DARBOĞAZ NOKTALARININ TESPİTİ**

Darboğaz adayları: bge-m3'ün işlemcide çalışması (97 ms) ve Python simülatörünün hızı. Simülatör yetersiz kalırsa yalnızca çekirdeği C ile yazılır (bkz. 2.5.1.1).

**6.1.6. HİZMET SEVİYESİ ANLAŞMASI UYUMLULUĞU KONTROLÜ**

Bir hizmet seviyesi anlaşması yoktur. Bunun karşılığı VY ile yapılan sözleşmedir: servis 2 saniye içinde, sabit biçimde cevap vermelidir. Uyum T13 testiyle kontrol edilir.

**6.2. HATA TESPİTİ VE DÜZELTME**

**6.2.1. SİSTEM GÜNLÜKLERİNİN DÜZENLİ İNCELENMESİ**

Servis hata cevaplarını (boş metin, çok uzun metin, model yok, iç hata) kodlarıyla kaydeder; bu kayıtlar her test turundan sonra gözden geçirilir.

**6.2.2. HATA RAPORLARININ ÇÖZÜMLENMESİ**

Hatalar üç gruba ayrılır: yanlış sonuç (simülatör referansla uyuşmuyor), çökme ve yavaşlık. Yanlış sonuç her zaman en önce ele alınır.

**6.2.3. KRİTİK HATALARIN ACİL MÜDAHALE İLE ÇÖZÜLMESİ**

Simülatörün referanstan farklı sonuç vermesi kritik hatadır; düzeltilene kadar servis referans yoluyla çalışır ve simülatör devre dışı bırakılır.

**6.2.4. KÜÇÜK HATALARIN PLANLI BAKIM DÖNEMLERİNDE GİDERİLMESİ**

Görüntüleyicideki görsel sorunlar gibi sonucu etkilemeyen hatalar, ilgili adımın sonunda topluca düzeltilir.

**6.2.5. KÖK NEDEN ÇÖZÜMLEMESİNİN YAPILMASI**

Simülatör hatalarında kök neden, iz dosyasında referansla ilk ayrışan komut bulunarak aranır.

**6.2.6. HATA TEKRARINI ÖNLEYİCİ TEDBİRLERİN ALINMASI**

Bulunan her hata için o hatayı yakalayan yeni bir test eklenir; aynı hata bir daha sessizce geçemez.

**6.2.7. HATA TAKİP SİSTEMLERİNİN KULLANILMASI**

Hatalar ve çözümleri proje notlarına (Notion) ve git kayıt mesajlarına yazılır.

**6.3. VERİ YEDEKLEME VE GÜVENLİK**

**6.3.1. OTOMATİK YEDEKLEME SİSTEMLERİNİN KONTROLÜ**

Kod ve ayar dosyaları her adımda git ile kaydedilir ve GitHub'a gönderilir. Ham vektör önbelleği depoya eklenmez; gerektiğinde hazırlık betiğiyle yeniden üretilir.

**6.3.2. YEDEKLEME STRATEJİLERİNİN TEST EDİLMESİ**

Yedeklemenin işe yaradığı, depo boş bir klasöre indirilip kurulum adımlarıyla çalıştırılarak denenir.

**6.3.3. VERİ GERİ YÜKLEME TESTLERİNİN YAPILMASI**

Hazırlık betiği silinen önbelleği ve PCA dosyasını yeniden üretebilmelidir; bu, parmak izinin aynı çıkmasıyla doğrulanır.

**6.3.4. GÜVENLİK AÇIKLARININ TARANMASI**

Servis dışarıya kapalıdır (127.0.0.1). Bağımlılıklar `uv` kilit dosyasıyla sabitlenir; bilinen açıklar için bağımlılık listesi teslim öncesi gözden geçirilir.

**6.3.5. SIZMA TESTLERİNİN GERÇEKLEŞTİRİLMESİ**

Sızma testi yerine servise bozuk, çok uzun ve içinde talimat bulunan metinler gönderilerek dayanıklılığı denenir (T13).

**6.3.6. ERİŞİM KONTROLLERİNİN GÖZDEN GEÇİRİLMESİ**

Servisin kimlik doğrulaması yoktur, çünkü yalnızca aynı bilgisayardan erişilebilir. Kullanıcı ve yetki yönetimi VY'nin sorumluluğundadır.

**6.3.7. GÜVENLİK YAMALARININ UYGULANMASI**

Python ve kütüphane güncellemeleri kilit dosyası üzerinden kontrollü yapılır; güncellemeden sonra bütün testler yeniden çalıştırılır.

**6.3.8. ŞİFRELEME PROTOKOLLERİNİN GÜNCELLENMESİ**

Servis aynı bilgisayar içinde çalıştığından ağ şifrelemesi gerekmez. Gerçek kullanımda servis ile VY arasında https kullanılmalıdır.

**6.4. KOD YENİDEN YAPILANDIRMA VE EN İYİLEME**

**6.4.1. KODUN YENİDEN YAPILANDIRILMASI**

Her adımın sonunda yazılan kod okunabilirlik açısından gözden geçirilir; tekrar eden kısımlar ortak fonksiyonlara alınır (ör. 32-bit taşma kuralı tek yerde, `sayilar.py`).

**6.4.2. GEREKSİZ KOD PARÇALARININ TEMİZLENMESİ**

Kullanılmayan deneme kodları ve eski en yakın örnek yöntemi yalnızca karşılaştırma için gerekli kadarıyla tutulur.

**6.4.3. ALGORİTMALARIN EN İYİLENMESİ**

Algoritma iyileştirmesi bu projenin konusudur: aynı sınıflandırma RISC, CISC ve hibrit mimaride yazılıp çevrim sayıları karşılaştırılır; AI-3'ün optimizasyonu da elle yazılan kodla kıyaslanır.

**6.4.4. KOD KALİTESİ ÖLÇÜTLERİNİN İYİLEŞTİRİLMESİ**

Kod kalitesinin ölçütü, her fonksiyonun bir testle doğrulanabilmesi ve her dosyanın başındaki açıklamanın güncel olmasıdır.

**6.4.5. TASARIM KALIPLARININ UYGULANMASI**

Simülatörde her boru hattı aşaması ayrı bir fonksiyon olarak yazılır; mimari kipleri (RISC, CISC, hibrit) aynı arayüzü paylaşır, böylece karşılaştırma aynı koşullarda yapılır.

**6.4.6. KOD KUSURLARININ GİDERİLMESİ**

Sabit sayıların koda gömülmesi, testsiz fonksiyon ve sessizce yutulan hata kusur sayılır ve düzeltilir.

**6.4.7. TEKNİK BORCUN AZALTILMASI**

Geçici çözümler (ör. AI-6'dan önce kullanılan tür ortalaması modeli) proje notlarında "geçici" olarak işaretlenir ve yerini kalıcı çözüm alınca kaldırılır.

**6.5. VERİ TABANI BAKIMI**

**6.5.1. DİZİNLERİN YENİDEN OLUŞTURULMASI VE EN İYİLENMESİ**

BOM veritabanı kullanmaz (bkz. 1.1.2.2). Bunun karşılığı, PCA ve ağırlık dosyalarının veri değişince hazırlık ve eğitim betikleriyle yeniden üretilmesidir.

**6.5.2. VERİ TABANI PARÇALANMASININ GİDERİLMESİ**

Veritabanı olmadığı için parçalanma sorunu yoktur. Ağırlıklar ve vektörler bellekte art arda, satır satır tutulur.

**6.5.3. ESKİ KAYITLARIN ARŞİVLENMESİ**

Eski benchmark sonuçları silinmez, tarihleriyle birlikte ayrı bir klasörde saklanır.

**6.5.4. VERİ BÜTÜNLÜĞÜ KONTROLLERİNİN YAPILMASI**

Veri bütünlüğü parmak iziyle kontrol edilir: metinler ya da model değişirse parmak izi değişir ve eski vektörler kullanılmaz.

**6.5.5. VERİ TABANI İSTATİSTİKLERİNİN GÜNCELLENMESİ**

Veritabanı istatistiği karşılığı olarak, eğitim verisindeki olay türü dağılımı (`veri/siniflar.json`) her yeniden eğitimde güncellenir.

**6.5.6. SAKLI YORDAMLARIN EN İYİLENMESİ**

Saklı yordam yoktur. En yakın karşılığı simülatörde çalışan assembly programıdır; bu programın en iyilenmesi 6.4.3'te ele alınmıştır.

**6.5.7. VERİ TABANI BOYUTUNUN KONTROL EDİLMESİ**

Diskteki en büyük dosya ham vektör önbelleğidir (~2 MB); boyutu teslim öncesi kontrol edilir.

**6.6. SİSTEM KAYNAKLARININ EN İYİLENMESİ**

**6.6.1. BELLEK SIZINTILARININ TESPİTİ VE DÜZELTİLMESİ**

Servis uzun süre çalıştırılarak bellek kullanımının artıp artmadığı izlenir; bge-m3 yalnızca bir kez yüklenir.

**6.6.2. DİSK ALANININ TEMİZLENMESİ**

Benchmark çıktıları ve iz dosyaları belirli bir sayıdan sonra eski olanlardan başlanarak temizlenir.

**6.6.3. GEÇİCİ DOSYALARIN SİLİNMESİ**

Önbellek klasörü (`veri/onbellek/`) geçici sayılır; silinse de hazırlık betiği yeniden oluşturur.

**6.6.4. GÜNLÜK DOSYALARININ DÖNDÜRÜLMESİ**

Simülatörün iz dosyası her çalıştırmada üzerine yazılır (`iz/son_calisma.json`), bu nedenle sınırsız büyümez.

**6.6.5. AĞ TRAFİĞİNİN ÇÖZÜMLENMESİ**

Ağ trafiği yalnızca VY ile servis arasındaki küçük JSON mesajlarından oluşur; bir çağrı yaklaşık birkaç yüz bayttır.

**6.6.6. ÖNBELLEK MEKANİZMALARININ EN İYİLENMESİ**

Ham vektörler parmak izine bağlı bir önbellekte tutulur; metinler değişmedikçe bge-m3 yeniden çalıştırılmaz. Simülatördeki cache modeli isteğe bağlı olarak ölçülür.

**6.6.7. YÜK DENGELEME AYARLARININ GÖZDEN GEÇİRİLMESİ**

Prototip tek bilgisayarda tek servis olarak çalıştığı için yük dengeleme uygulanmaz. Gerçek kullanımda servis birden fazla kopya olarak çalıştırılabilir, çünkü metin saklamaz ve kopyalar arasında paylaşılan durum yoktur.

**6.7. LİSANS YÖNETİMİ**

**6.7.1. YAZILIM LİSANSLARININ ENVANTERİNİN TUTULMASI**

Kullanılan araçların lisansları 1.7.1.2'deki tabloda tutulur.

**6.7.2. LİSANS YENİLEME TARİHLERİNİN TAKİBİ**

Süreli ya da ücretli lisans olmadığı için yenileme takibi gerekmez.

**6.7.3. LİSANS UYUMLULUĞUNUN SAĞLANMASI**

RARS yalnızca doğrulama aracı olarak kullanılır ve depoda dağıtılmaz; bge-m3'ün MIT lisans metni korunur.

**6.7.4. KULLANILMAYAN LİSANSLARIN TESPİT EDİLMESİ**

Ücretli lisans olmadığından iptal edilecek lisans yoktur.

**6.7.5. LİSANS MALİYETLERİNİN EN İYİLENMESİ**

Maliyet zaten 0 TL'dir; bulut API'si yerine yerel modeller seçilerek kullanım ücreti doğması önlenmiştir.

**6.7.6. AÇIK KAYNAK BİLEŞENLERİN LİSANS KONTROLÜ**

AI-3'te kullanılacak kod modelinin lisansı model seçilirken kontrol edilir ve README'ye yazılır.

**6.8. BELGELENDİRME GÜNCELLEME**

**6.8.1. SİSTEM DEĞİŞİKLİKLERİNİN BELGELERE İŞLENMESİ**

Mimari ya da model değişikliği önce bu belgeye ve proje notlarına, ardından koda işlenir.

**6.8.2. UYGULAMA PROGRAMLAMA ARAYÜZÜ BELGELERİNİN GÜNCELLENMESİ**

VY ile sözleşme `servis/sozlesme.json` dosyasındadır; değişiklik iki projede birlikte yapılır ve sürüm numarası artırılır.

**6.8.3. KULLANICI KILAVUZLARININ GÖZDEN GEÇİRİLMESİ**

Kullanıcı kılavuzu yerine görüntüleyicinin kullanımı ve demo adımları README'de anlatılır.

**6.8.4. TEKNİK BELGELENDİRMENİN GÜNCEL TUTULMASI**

Komut seti (`isa/komut_seti.json`) ve simülatör ayarları (`simulator/ayarlar.json`) teknik belgenin parçasıdır; taslak alanlar karar verildikçe güncellenir.

**6.8.5. SORUN GİDERME REHBERLERİNİN GÜNCELLENMESİ**

Sık karşılaşılan sorunlar (model indirilemiyor, ekran kartı görünmüyor, simülatör referansla uyuşmuyor) ve çözümleri README'de bir bölümde toplanır.

**6.8.6. MİMARİ ŞEMALARININ REVİZE EDİLMESİ**

BOM akış şeması (`sistem_analizi/diyagramlar/BOM_akisi`) mimari değiştikçe yeniden çizilir.

7. **SÜREÇ YÖNETİMİ VE KOORDİNASYON**

   **7.1. İLETİŞİM VE KOORDİNASYON**

   **7.1.1. PAYDAŞ İLETİŞİM MATRİSİ**

| Paydaş | Verilen bilgi | Sıklık |
| --- | --- | --- |
| BOM ders hocası | Mimari kararlar, ölçüm sonuçları, sunum | Ders görüşmelerinde ve teslimde |
| VY projesi | Sözleşme ve değişiklikleri | Sözleşme değiştiğinde |
| Proje sahibi | Günlük durum ve kararlar | Her çalışma gününün sonunda (Notion) |

**7.1.2. DÜZENLİ DURUM TOPLANTILARI**

Ekip olmadığı için toplantı yerine her çalışma gününün sonunda bir durum kontrolü yapılır: akışta neredeyiz, ne bitti, ne kaldı. Mimari kararlar için ders hocasıyla görüşülür.

**7.1.3. YÜKSELTME PROSEDÜRLERİ**

Bir sorun bir gün içinde çözülemezse 1.6.2.2'deki yedek plan uygulanır; yedek plan da yetmezse ders hocasına danışılır.

**7.1.4. İLETİŞİM ŞABLONLARI**

Her adımın başında aynı durum kartı kullanılır (akıştaki yeri, yapılan iş, ilişkili dosyalar). Git kayıt mesajları türüne göre başlar (ör. `feat`, `docs`, `test`).

**7.1.5. ZAMAN ÇİZELGESİ KOORDİNASYONU**

BOM ve VY aynı kişi tarafından geliştirildiği için iki takvim birlikte planlanır: VY 7. günde sahte BOM ile çalışır, gerçek servis BOM'un 8. gününde devreye girer (bkz. 4.1.1).

**7.1.6. EKİPLER ARASI İŞ BİRLİĞİ**

Ayrı ekipler yoktur. İki proje arasındaki iş birliğinin tek noktası sözleşmedir; iki tarafın birbirinin iç yapısına bağlı olmaması bu sayede sağlanır.

**7.2. KALİTE GÜVENCESİ**

**7.2.1. KOD İNCELEME SÜREÇLERİ**

Kod yapay zekâ destekli araçla yazılır; proje sahibi her dosyayı satır satır inceler ve anlamadığı yer kalmayana kadar kaydetmez.

**7.2.2. KALİTE KAPILARININ TANIMI**

Her adımın kapısı o adımın testidir (bkz. 3.1.1.2): örneğin simülatör T4'ü geçmeden servis simülatöre geçirilmez.

**7.2.3. TEST STANDARTLARI**

Testler `tests/` klasöründedir, her biri tek komutla çalışır ve her kontrol için "TAMAM" ya da "HATA" yazar. Rastgele veri kullanan testler 112 tohumuyla çalışır.

**7.2.4. KALİTE ÖLÇÜTLERİNİN TAKİBİ**

Doğruluk, kaçırılan kritik çağrı ve çevrim sayısı her adımdan sonra proje notlarına işlenir; hedeften uzaklaşma erken fark edilir.

**7.2.5. HATA YÖNETİMİ**

Hatalar etkisine göre sıralanır: yanlış sonuç, çökme, yavaşlık, görünüm. Her hata için kök neden ve onu yakalayan test kaydedilir (bkz. 6.2).
