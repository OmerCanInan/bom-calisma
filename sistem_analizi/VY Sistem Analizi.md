**112 Acil Çağrı Yönetim ve Sevk Sistemi (Veri Yapıları projesi) – sistem analizi ve tasarımı (taslak)**

1. **PLANLAMA**

   **1.1. mevcut adımların alt adımlarının belirlenmesi ve açıklanması**

   **1.1.1. bilgilerin toplanması**

**1.1.1.1. belge incelemesi**

**112 Acil Çağrı Sistemi için yapılan belge incelemesi**

Mevcut 112 sisteminin işleyişi; mevzuat, il yönergeleri, akademik çalışmalar ve kurum açıklamaları üzerinden incelenmiştir. Merkezlerde görüşme ve gözlem yapılamadığından bu belgeler projenin birincil bilgi kaynağıdır. İnceleme 14 Aralık 2026 tarihinde yapılmıştır.

Aşağıdaki tabloda incelenen belgeler, bakılan bölümler ve belgenin sistemimize katkısı yer almaktadır.

| # | Tür | Belge | Bakılan bölüm / madde | Sistemimize katkısı |
| --- | --- | --- | --- | --- |
| 1 | Mevzuat | [112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği](https://www.memurlar.net/haber/468058/112-acil-cagri-merkezleri-gorev-ve-calisma-yonetmeligi.html) (RG 16.05.2014, sayı 29002) | 27 maddenin tamamı; ayrıntılı olarak Md. 4, 6, 12, 14, 15, 20, 22, 23, 25 | Roller, çağrı akışı, gizlilik ve kayıt kuralları |
| 2 | İl yönergesi | [Sivas Valiliği 112 Acil Çağrı Merkezi Müdürlüğü Görev, Yetki ve Çalışma Esasları Yönergesi](https://www.112.gov.tr/kurumlar/112.gov.tr/IcSite/sivas//MEVZUAT/yonerge/yonerge_2023.pdf) (2023) | Dayanak ve tanımlar: acil çağrı yazılımı, araç takip sistemi, çağrı alıcı, çağrı yönlendirici, grup sorumlusu | Yönetmeliğin ilde nasıl uygulandığı; vardiya ve grup yapısı |
| 3 | Mevzuat | [Elektronik Haberleşme Sektöründe Acil Yardım Çağrı Hizmetlerine İlişkin Yönetmelik](https://www.alomaliye.com/?p=22661) (RG 05.06.2012, sayı 28314) | Kapsam ve işletmeci yükümlülükleri | Aramanın merkeze ulaştığı kanal; arama arayüzümüzün gerçek karşılığı |
| 4 | Mevzuat | [Ambulanslar ve Acil Sağlık Araçları ile Ambulans Hizmetleri Yönetmeliği](https://www.resmigazete.gov.tr/eskiler/2025/01/20250108-2.htm) (RG 08.01.2025, sayı 32776) | Tanımlar: Acil Sağlık Otomasyon Sistemi (ASOS), ekip sorumlusu | Ambulans biriminin durum bilgisi |
| 5 | Mevzuat | 6698 sayılı Kişisel Verilerin Korunması Kanunu | Md. 6: özel nitelikli kişisel veriler (sağlık verisi) | Ses kaydı, metin, konum ve sağlık bilgisinin işlenme kuralları |
| 6 | Teşkilat | [112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'nün kuruluşu](https://www.yeniasir.com.tr/gundem/2026/10/31/bakan-ciftci-duyurdu-112-acil-cagri-sisteminde-yeni-donem-basliyor) (Cumhurbaşkanlığı Kararnamesi, 2026) | Bakanlık açıklaması; kararname metni ayrıca incelenmemiştir | Güncel kurum yapısı: il merkezleri valiliğe bağlı il müdürlüklerine dönüştü |
| 7 | Akademik | [Bahadır, M. ve İnce, C. (2024). Yeni Nesil 112 Acil Çağrı Merkezleri Projesi ve Bileşenleri Üzerine Bir Değerlendirme. Afet ve Risk Dergisi, 7(2), 525–545](https://dergipark.org.tr/en/download/article-file/3409853) | Çağrı akışı, kullanılan teknoloji, personel görüşmelerinin bulguları (Bitlis örneği) | Mevcut iş akışı ve sorunlar; 1.2 bölümünün ana kaynağı |
| 8 | Akademik | [Tan, Ö. (2025). Acil Çağrı Merkezine Gelen Çağrıların Doğal Dil İşleme Yöntemleri ile Sınıflandırılması: Bilecik 112 Acil Çağrı Merkezi Örneği. Yüksek lisans tezi, Bilecik Şeyh Edebali Üniversitesi](https://acikkaynak.bilecik.edu.tr/bitstreams/2524074d-5a1f-4258-a09d-61b01184ca65/download) | Özet, 112 işleyişi bölümü, kullanılan yöntemler | Çağrı metnini yapay zekâ ile sınıflandıran en yakın çalışma; asılsızlık tahmini (AI-2) için karşılaştırma tabanı |
| 9 | İstatistik | [2026 Cumhurbaşkanlığı Yıllık Programı, Güvenlik Hizmetleri bölümü](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497) (haber aracılığıyla) | 112 çağrı sayısı ve çağrı türü oranları | Asılsızlık tahmininin gerekçesi |
| 10 | Kurum açıklaması | Erzurum ve Kayseri 112 merkezlerinin süre açıklamaları ([Erzurum](https://www.mynet.com/acil-cagrilarin-tek-merkezde-toplanmasi-vakalara-mudahaleyi-hizlandirdi-180104886501), [Kayseri](https://www.haberturk.com/kayseri-haberleri/116518192-kayseride-gecen-yil-112ye-gelen-cagrilarin-yuzde-41i-asilsiz-cikti)) | Çağrı karşılama ve ekip çıkış süreleri | Sistemimizin hız hedefi |
| 11 | Uygulama | [Hayat 112 Acil mobil ihbar uygulaması](https://www.donanimhaber.com/turkiye-nin-yeni-dijital-ihbar-platformu-hayat-112-acil--205953) (Mayıs 2026) | Bakanlığın tanıtım bilgileri | Uygulamadan arama fikrimizin gerçekteki karşılığı |

**Yönetmelikten çıkarılan bulgular**

Yönetmelik, mevcut sistemin en temel belgesidir. İncelenen metin 2014 tarihli ilk hâlidir; sonraki değişiklikler ve 2026 teşkilat düzenlemesi bu metinde yer almamaktadır.

| Madde | Ne düzenliyor | Sistemimizle bağlantısı |
| --- | --- | --- |
| Md. 4 – Tanımlar | Acil çağrı, acil çağrı yazılımı, araç takip sistemi, çağrı alıcı, çağrı yönlendirici, konsol ve operasyon merkezi tanımlanır. "Vaka" ayrıca tanımlanmaz; yalnızca "vaka kaydı" ve "vaka formu" olarak geçer. | Belgelerimizde aynı terimler kullanılacak. "Vaka" tanımını kendimiz yapacağız. |
| Md. 6 – Müdürlüğün görevleri | Çağrıları 24 saat karşılamak, kurumlara yönlendirmek ve koordinasyonu sağlamak. Asılsız ihbarla hattı meşgul edenleri tespit etmek de görevler arasındadır. | Asılsızlık tahmininin mevzuattaki dayanağı. |
| Md. 12 – Çağrı alıcının görevleri | Çağrının acil olup olmadığına karar verir. Acilse vaka kaydı açar, konum sorgular ve çağrıyı ilgili kuruma aktarır. Acil olmayan ya da asılsız çağrıları sonlandırır. | Anlam puanı, kelime puanı ve asılsızlık olasılığı bu karar anını destekler. Karar yine personelde kalır. |
| Md. 14 – Çağrı yönlendiricinin görevleri | Aktarılan çağrıyı gecikmeden karşılar ve aciliyeti değerlendirir. Birden fazla kurum gerekiyorsa koordinasyonu sağlar. En uygun ve en yakın ekibi yönlendirir. | Öncelik kuyruğu, birden fazla birim türü, Dijkstra / A\* ile en uygun 3 müsait birimin önerilmesi. |
| Md. 15 – Kurumlara özgü görevler | Ekiplerin hareket süreleri araç takip sisteminden izlenir ve kaydedilir. | Birim durumları (müsait, yolda, olay yerinde) ve haritada birim konumları. |
| Md. 20 – Hizmet içi eğitim | Harita kullanımı, çağrı alma, iletişim, stres yönetimi ve veri gizliliği eğitimleri. | Arayüzün öğrenilebilirliği; kullanıcı eğitimi bölümüne girdi. |
| Md. 22 – Veri paylaşımı ve güvenliği | Merkezdeki kişisel bilgiler gizlidir. Kayıtlar yalnızca yetkili mercilerle paylaşılır. | Gizlilik, KVKK ve etik fizibilite bölümlerinin dayanağı. |
| Md. 23 – Yaptırımlar | Asılsız ihbara 5326 sayılı Kabahatler Kanunu'na göre idari para cezası verilir. 2014 metnindeki tutar 250 TL'dir, tekrarında iki katına çıkar. | Asılsız çağrı sorununun yasal boyutu. Güncel ceza tutarları metindekinden farklıdır. |
| Md. 25 – Kayıtların saklanması | Vaka kaydı açılan çağrılar on yıl, açılmayan çağrılar bir yıl saklanır. | Çağrı geçmişi ve arayan geçmişi yapılarımızın saklama süresi. |

**Belgelerden çıkarılan mevcut iş akışı**

1. Vatandaş 112'yi arar. Eski acil numaraların tamamı 112'de birleşmiştir.
2. Çağrı alıcı çağrıyı karşılar; olayın ne olduğunu ve nerede olduğunu öğrenir (Md. 12). Kayseri merkezinin açıklamasına göre bu adım yaklaşık 90 saniye sürer.
3. Acil çağrı için vaka kaydı açılır, konum sorgulanır, aynı olayla ilgili tekrar çağrılar birleştirilir. Asılsız ya da kapsam dışı çağrılar sonlandırılır.
4. Çağrı, kurum temsilcisi olan çağrı yönlendiriciye aktarılır. Yönlendirici en uygun ve en yakın ekibi sevk eder (Md. 14).
5. Ekibin hareketi, araç takip sistemi bulunan kurumlarda harita üzerinden izlenir (Md. 15).
6. Çağrı kayıt altına alınır ve yönetmelikteki sürelerle saklanır (Md. 25).

Bu akışta önceliklendirme tamamen personelin yorumuna dayanmaktadır. İncelenen kamuya açık belgelerde otomatik bir risk puanı ya da sıralama kuralı bulunmamıştır. Sistemimiz 2. ve 4. adımlar arasına karar destek olarak girmektedir.

**Belgeler arasındaki çelişkiler**

- Yönetmeliğin yayım tarihi Sivas yönergesinde 06.05.2014 olarak yazılmıştır. Resmi Gazete tarihi 16.05.2014'tür; belgelerimizde bu tarih kullanılmıştır.
- Tan (2025) ses kayıtlarının beş yıl saklandığını belirtmektedir. Yönetmelik (Md. 25) vaka kaydı açılan çağrılar için on yıl öngörmektedir; belgelerimizde yönetmelik esas alınmıştır.

**İncelemenin sınırları**

- Merkezlerin iç prosedürleri, Yeni Nesil 112 yazılımının teknik dokümantasyonu ve bütçe bilgileri kamuya açık değildir.
- Merkezlerde yüz yüze görüşme yapılmamıştır. Personelin görüşleri yayımlanmış görüşmelerden derlenmiştir (bkz. 1.1.1.2).
- İstatistikler ve süre bilgileri haber kaynaklarından alınmıştır. Bu bilgiler tabloda haber kaynağı olarak işaretlenmiştir.
- Projede kullanılacak teknik belgeler (OpenStreetMap, Leaflet, FastAPI ve faster-whisper belgeleri) geliştirme aşamasında incelenecektir.

**1.1.1.2. yüz yüze görüşme**

**112 Acil Çağrı Sistemi için yüz yüze görüşme**

Proje süresince 112 merkezlerinde doğrudan görüşme yapılamamıştır. Bu nedenle bölümde, daha önce yayımlanmış görüşmelerden derlenen bulgular yer almaktadır.

**A. Yayımlanmış görüşmelerden derlenen bulgular**

Aşağıdaki kaynaklarda 112 personeli ve merkez müdürleriyle yapılmış görüşmeler yer almaktadır. Akademik kaynak nitel araştırmaya, diğerleri basına verilen röportajlara dayanır.

| Kaynak | Görüşülen | Yöntem | Öne çıkan bulgular | Sistemimizde karşılığı |
| --- | --- | --- | --- | --- |
| [Bahadır ve İnce (2024), Afet ve Risk Dergisi](https://dergipark.org.tr/en/download/article-file/3409853) | Bitlis 112 merkezinin çağrı karşılama ve çağrı yönlendirme personeli | Nitel araştırma, yarı yapılandırılmış görüşme | Şive ve dil sorunları; panik hâlindeki arayanlar; adresin tekrar tekrar sorulmasına itiraz eden arayanlar; dağlık bölgelerde telsiz kapsama sorunu; personel azlığı ve uzun vardiyalar; yönlendiricilere özel eğitim verilmemesi. Ön çağrı birimi asılsız çağrıları elemekte faydalı bulunmuş, ancak aktarmada süre kaybı olduğu belirtilmiş. | Anlam puanı (BOM servisinden), asılsızlık tahmini, bilgi kartı |
| [Kayseri 112 merkez müdürü röportajı (2026)](https://www.haberturk.com/kayseri-haberleri/116518192-kayseride-gecen-yil-112ye-gelen-cagrilarin-yuzde-41i-asilsiz-cikti) | Merkez müdürü | Basın röportajı | Çağrı karşılayıcı olayın ne ve nerede olduğunu yaklaşık 90 saniyede öğrenir; toplam 1,5 dakika üst sınır kabul edilir. Yaz aylarında çağrı sayısı artar. Bazı vatandaşlar bilgi danışmak için arar. | Hız hedefi, yük testi |
| [Kayseri 112 personel ve müdür açıklamaları (2025)](https://www.trthaber.com/haber/turkiye/112ye-duduklu-tencerenin-nasil-acilacagini-sordular-907618.html) | Merkez müdürü ve çağrı karşılayıcılar | Basın röportajı | Gereksiz arayanlara 1.500 TL, asılsız ihbarda bulunanlara 15.000 TL idari para cezası uygulanır. Personel gereksiz çağrı örnekleri vermiştir (asansör gelmiyor diye polis istemek gibi). | Asılsızlık modelinin (AI-2) eğitim örnekleri |
| [Erzurum 112 merkezi açıklaması](https://www.mynet.com/acil-cagrilarin-tek-merkezde-toplanmasi-vakalara-mudahaleyi-hizlandirdi-180104886501) | Merkez yetkilileri | Basın açıklaması | Ekibin ihbarı alıp binadan çıkış süresi 80 saniyeye düşmüştür. Türkiye ortalaması 86,98 saniye, Erzurum hedefi 60 saniyedir. | Sistemin hız hedefi |
| [İstanbul 112 merkez müdürü](https://www.sozcu.com.tr/vali-yerlikaya-112-acil-cagri-merkezine-gelen-cagrilarin-yuzde-55i-asilsiz-wp6670067) | Merkez müdürü | Video açıklama | Günde yaklaşık 55 bin çağrı gelir; yılın ilk sekiz ayındaki çağrıların yaklaşık yüzde 55'i asılsızdır. | Eşzamanlı çağrı yükü, asılsızlık tahmini |
| [Tunceli 112 merkez müdürü](https://www.sozcu.com.tr/turkiye-de-ilk-olabilir-gelmeyen-o-telefon-birincilige-yukseltti-p284816) | Merkez müdürü | Basın röportajı | Yılda 86.294 çağrı 22 personelle karşılanır; en çok yardım istenen alan sağlıktır. | Küçük il ölçeğinde personel/çağrı oranı |
| [Sivas 112 eğitim sorumlusu](https://www.hurriyet.com.tr/haberleri/gereksiz-ve-asilsiz-cagrilar) | Eğitim sorumlusu | Basın röportajı | Panik hâlindeki bir çocuk "burada çok ölü var" diye aramış; personel olayı ve yerini sorgulayarak doğrulamak zorunda kalmıştır. | Çelişki uyarısı: anlam ve kelime puanı uyuşmadığında operatör uyarılır |

Bu görüşmelerden çıkan ortak sonuç: Çağrının anlaşılması ve önceliklendirilmesi tamamen personelin deneyimine bağlıdır. Panik, şive ve asılsız çağrılar bu kararı zorlaştırmaktadır.

**1.1.1.3. PAYDAŞ GÖRÜŞMESİ**

Paydaşlarla doğrudan görüşme yapılmamıştır. Paydaş analizi, 1.1.1.1 ve 1.1.1.2'de incelenen kaynaklardan (Yönetmelik, Bahadır ve İnce 2024, merkez müdürlerinin açıklamaları) derlenmiştir.

| Grup | Paydaş | Beklentisi / sorunu | Sistemimizde karşılığı |
| --- | --- | --- | --- |
| İç | Çağrı alıcı | Çağrının aciliyetine hızlı karar vermek (Md. 12); panik, şive ve asılsız çağrılar kararı zorlaştırıyor | Anlam ve kelime puanı, asılsızlık etiketi |
| İç | Çağrı yönlendiriciler (sağlık, emniyet, itfaiye vb.) | En uygun ve en yakın ekibi seçmek, kurumlar arası koordinasyon (Md. 14); polis sevki iki adımlı | Öncelik kuyruğu, en uygun 3 birim (Dijkstra, seçmeli sıralama) |
| İç | Grup sorumlusu, merkez müdürü | Süre hedeflerine uymak (Erzurum hedefi 60 sn), istatistik ve rapor (Md. 7, 24) | Süre ölçümü, çağrı kayıtları |
| Dış | Arayan vatandaş | Hızlı yardım; adresini tekrar tekrar söylememek | Ses→metin, bilgi kartı |
| Dış | Hizmet veren kurumlar (EGM, Sağlık, İtfaiye, AFAD, Jandarma) | Hizmeti kendi mevzuatına ve sistemlerine göre sunmak (Md. 13) | Kurum sistemleriyle entegrasyon kapsam dışı |
| Dış | İçişleri Bakanlığı, 112 Genel Müdürlüğü | Mevzuata uyum, kişisel verinin gizliliği (Md. 22) | KVKK ve gizlilik kuralları |
| Operasyonel | Sahadaki ekipler (ambulans, polis, itfaiye) | Doğru adres, doğru öncelik; dağlık bölgede telsiz sorunu | Harita, rota, birim durumu |
| Kullanıcı geri bildirimi | Arayanlar (personelin aktardığı) | Adresin tekrar sorulmasına itiraz, dil sorunu | Konumun bir kez alınıp kartta tutulması |

**1.1.1.4. mevcut sistemin takip edilmesi(gözlem)**

112 Acil Çağrı Merkezlerinde mevcut sistemin takibi (gözlem) yapılmamıştır. Mevcut iş akışı 1.1.1.1'deki belgelerden çıkarılmıştır.

**1.1.2.  fizibilite ve risk değerlendirme raporu**

**1.1.2.1. mantıksal fizibilite**

**Problemin doğrulanması**

Mevcut 112 sisteminde çağrının aciliyetine çağrı alıcı karar verir, ekibi çağrı yönlendirici seçer (Yönetmelik Md. 12, 14). İncelenen kamuya açık belgelerde otomatik bir risk puanı ya da öncelik sırası bulunmamıştır; bu karar tamamen personelin deneyimine bağlıdır. Kararı zorlaştıran üç etken vardır:

- [2026 Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497)'na göre çağrıların yalnızca %37,58'i asıllıdır; %28,83'ü asılsız çıkmış, %33,59'u anons sırasında kapanmıştır.
- Personel panik hâlindeki arayanlardan, şive ve dil sorunlarından söz etmektedir ([Bahadır ve İnce, 2024](https://dergipark.org.tr/en/download/article-file/3409853)).
- Süre hedefleri sıkıdır: [Erzurum](https://www.mynet.com/acil-cagrilarin-tek-merkezde-toplanmasi-vakalara-mudahaleyi-hizlandirdi-180104886501)'da ekip çıkış süresi 80 saniye, hedef 60 saniyedir.

**Çözümün işlevsel uygunluğu**

Önerilen sistem personelin yerini almaz, karar destek aracı olarak çalışır. Çağrı metninden kelime puanı ve asılsızlık olasılığı hesaplanır, anlam puanı BOM servisinden alınır; çağrılar puana göre sıralanır, aynı olayın tekrar çağrıları birleştirilir ve en yakın müsait birimler önerilir. Son kararı personel verir ve puanı düzeltebilir. Yönetmelikteki roller ve iş akışı değişmez.

**Hedef ile çözümün tutarlılığı**

| Hedef | Çözümdeki karşılığı |
| --- | --- |
| Aciliyet kararını hızlandırmak | Anlam ve kelime puanı, bilgi kartı |
| Yoğun anda doğru çağrıyı öne almak | Max-heap öncelik kuyruğu, increase-key |
| Asılsız çağrıya harcanan zamanı azaltmak | Asılsızlık etiketi (çağrıyı kapatmaz) |
| En yakın ekibi hızlı bulmak | Harita, Dijkstra / A\* |
| Hesabı hızlı ve verimli yapmak | Her işe uygun, sıfırdan yazılmış veri yapıları (hash, heap, KD-ağacı, Union-Find, trie) ve LRU rota önbelleği |
| Çok sayıda yöneticinin aynı anda çalışabilmesi | Tek sıra halinde işlenen istekler, çağrıyı üstlenme ve sürüm numarası |

**Varsayımlar**

- Ses→metin dönüşümü (yerel Whisper) Türkçe acil çağrılarda kullanılabilir doğrulukta çalışır; çalışmazsa personelin vaka formuna yazdığı nota geçilir.
- Elle üretilen test çağrıları gerçek çağrı çeşitliliğini yeterince temsil eder.
- Personel, yapay zekânın önerdiği puanı karar destek olarak kabul eder.

**Fayda mantığı (ön analiz)**

Aciliyet kararı ve ekip seçimi saniyeler kısalırsa ekip çıkış süresi de kısalır. Asılsız çağrıların işaretlenmesi personelin dikkatini gerçek vakalara yöneltir.

**1.1.2.2. TEKNİK FİZİBİLİTE**

**Mevcut altyapıya genel bakış**

112 merkezleri İçişleri Bakanlığı'nın geliştirdiği Yeni Nesil 112 yazılımıyla çalışır; kurumların kendi sistemleri de bu yazılımın yanında çalışır (EGM'de POLNET, sağlıkta ASOS). Önerilen sistem bu altyapının yerine geçmez; tek bir dizüstü bilgisayarda çalışan bağımsız bir prototip olarak tasarlanmıştır.

**Donanım ve ağ gereksinimleri (ön değerlendirme)**

- Sunucu (FastAPI ve WebSocket), veri yapıları ve yerel ses→metin modeli tek bir dizüstü bilgisayarda çalışır. Geliştirmede kullanılan bilgisayarda 4 GB belleğe sahip bir ekran kartı (RTX 3050) bulunur; ses→metin modeli bu kartta çalışır.
- İnternet yalnızca harita verisinin ve modellerin bir kez indirilmesi için gereklidir. Çağrı verisi bilgisayardan dışarı çıkmaz.
- Ekranlar aynı bilgisayardan ya da yerel ağdaki başka cihazlardan (telefon, tablet) tarayıcıyla açılır.

**Yazılım entegrasyon noktaları**

| Bağlantı | Yöntem | Not |
| --- | --- | --- |
| Ekranlar ↔ motor | WebSocket | Canlı güncelleme; her ekran kendi rolüne göre süzülmüş veri alır |
| Motor → yerel Whisper | Python çağrısı | Ses→metin, ekran kartında |
| Motor → BOM servisi | Yerel HTTP | Dış sistem. Giden: çağrı metni. Gelen: {metin, olay türü, anlam puanı, çevrim sayısı}. Cevap gelmezse yalnızca kelime puanı kullanılır |
| Motor → harita | OpenStreetMap verisi | Yol grafı bir kez kurulur |
| 112 ve kurum sistemleri | — | Kapsam dışı |

**Veri yönetimi (ön taslak)**

Veritabanı kullanılmaz. Program çalışırken veriler bellekteki kendi veri yapılarımızda tutulur:

| Veri | Yapı | Temel işlem süresi |
| --- | --- | --- |
| Çağrı kayıtları | Ana kayıt tablosu (hash) | O(1) |
| Riskli ifadeler | Trie | O(metin uzunluğu) |
| Arayan geçmişi | Hash + kayan pencere | O(1) |
| Çağrı konumları | KD-ağacı | O(log n) |
| Aynı olayın çağrıları | Union-Find + geri alma yığını | ≈ O(1) |
| İşlem bekleyen çağrılar | Max-heap + yer tablosu | O(log n) |
| İşlemdeki vakalar | Hash | O(1) |
| Yöneticinin sıralı listesi, arşiv | Eklemeli sıralama ile sıralı tutulan listeler | Neredeyse sıralı veride O(n) |
| Yol ağı | Graf (komşuluk listesi) + KD-ağacı | Dijkstra / A\*: O((V+E) log V) |
| Rotalar | LRU önbelleği (hash + çift bağlı liste) | O(1) |
| Birimler | Hash + seçmeli sıralama (en iyi 3) | O(k·n) |
| Kullanıcılar, oturumlar, yetkiler | Hash | O(1) |

Kaydın kendisi yalnızca ana kayıt tablosunda durur; diğer yapılar yalnızca çağrı numarasını tutar. Kelime listesi, yol grafı ve birimler açılışta JSON dosyalarından okunur. Kalıcılık iki dosyayla sağlanır: her işlem `olaylar.jsonl` dosyasına bir satır olarak eklenir (program çökerse bu günlük baştan oynatılarak yapılar yeniden kurulur) ve kapanan vakalar `arsiv.jsonl` dosyasına yazılır.

**Performans ve ölçeklenebilirlik**

- Hedef yük setleri: 1 çağrı, eşzamanlı 100 çağrı, 10 bin sentetik senaryo (afet anındaki çağrı patlamasını temsil eder).
- Darboğaz adayları: ekran kartı olmadan ses→metin (çağrı başına 10–30 sn) ve 35 bin düğümlü yol ağında Dijkstra. İkincisi LRU rota önbelleği ve A\* ile hafifletilir.
- Birden fazla yönetici aynı anda çalışabilir; istekler motorda tek sırada işlendiği için iki kişi aynı birimi aynı anda atayamaz.
- Büyük ölçeklenebilirlik bu prototipin hedefi değildir.

**Felaket kurtarma ve süreklilik (teknik hazırlık)**

| Arıza | Yedek çözüm |
| --- | --- |
| Ses→metin çalışmıyor | Çağrı karşılayıcı metni elle yazar. Bu sürede çağrı "değerlendirme bekliyor" etiketiyle orta öncelikte (TURUNCU) bekler |
| BOM servisi cevap vermiyor | Yalnızca kelime puanı kullanılır; kartta "anlam puanı yok" yazar |
| AI-5 (LLM) çalışmıyor | Kartta açıklama metni çıkmaz; en iyi 3 birim önerisi veri yapılarıyla çalışmaya devam eder |
| Motor çöküyor | Açılışta işlem günlüğü (`olaylar.jsonl`) oynatılır; bekleyen ve işlemdeki çağrılar geri gelir |
| İnternet yok | Sistem etkilenmez; modeller ve harita yereldir |

**1.1.2.3. TEKNOLOJİK FİZİBİLİTE**

**Seçilen teknolojiler ve alternatifleri**

| İhtiyaç | Seçim | Değerlendirilen alternatif | Gerekçe |
| --- | --- | --- | --- |
| Ses→metin | Yerel Whisper (faster-whisper, large-v3-turbo, int8) | Groq Whisper (bulut), Azure Speech | Çağrı verisi bilgisayardan çıkmaz (KVKK Md. 6 ve 9); kota sınırı yoktur; ekran kartında yeterince hızlıdır |
| Anlam puanı | BOM servisi (dış sistem) | Aynı modelin VY içinde ayrıca çalıştırılması | İki proje birbirinden bağımsız kalır; VY yalnızca sabit biçimli bir sonucu kullanır |
| Asılsızlık tahmini (AI-2) | Sıfırdan yazılmış lojistik regresyon | Hazır makine öğrenmesi kütüphanesi | Ağırlıkları okunabilir ve açıklanabilir; tasarım ilkesine uygundur |
| LLM (AI-5, isteğe bağlı) | Ollama + yerel açık model | Bulut LLM | Veri dışarı çıkmaz |
| Backend / motor | Python, FastAPI + WebSocket | Node.js | Yapay zekâ ve veri yapıları kodu da Python'dadır; tek dil |
| Harita | OpenStreetMap + Leaflet | Google Maps | Açık veri, ücretsiz, Erzurum yol ağı indirilebilir |
| Veri yapıları | Sıfırdan Python | Hazır kütüphaneler, veritabanı | Her işlemin karmaşıklığı ve davranışı tam olarak kontrol edilir (bkz. 1.3.1, tasarım ilkesi) |
| Kimlik doğrulama | Kullanıcı adı ve şifre (pbkdf2 + tuz), oturum anahtarı | Kurum kimlik sistemi | Prototip için yeterlidir; gerçek kullanımda kurum kimlik sistemi gerekir |

**Mevcut yetkinlik ve eğitim ihtiyacı**

| Alan | Durum | İhtiyaç |
| --- | --- | --- |
| Python (temeller dahil), FastAPI, git | Var | — |
| Big-O gösterimi ve karmaşıklık analizi | Öğreniliyor | Kodlamadan önce tamamlanmalı |
| Veri yapıları (hash, heap, trie, KD-ağacı, Union-Find, graf, LRU) ve sıralama algoritmaları | Öğreniliyor | Teori oturumları |
| Lojistik regresyon | Yeni | Yapay zekâ teorisi oturumu |
| WebSocket, Leaflet | Yeni | Kodlama aşamasında öğrenilecek |

**Tedarikçi durumu ve riskler**

- Tüm modeller ve araçlar yereldir; dış bir servise ya da kotaya bağımlılık yoktur.
- Tek dış bağımlılık BOM servisidir. Sabit bir sözleşmeyle bağlanır ve cevap vermediğinde sistem yedek yolla çalışmaya devam eder.
- Ekran kartı olmayan bir bilgisayarda ses→metin yavaşlar (çağrı başına 10–30 sn). Bu durumda demo metin girişiyle yapılabilir.

**Lisans ve maliyet**

Kullanılan tüm bileşenler açık kaynaktır; lisans maliyeti 0 TL'dir. Lisans koşulları 1.7.1.2'de ayrıntılı incelenmiştir.

**1.1.2.4. OPERASYONEL FİZİBİLİTE**

**İş akışı ve süreç değişiklikleri**

| Mevcut adım | Sistemle birlikte |
| --- | --- |
| Çağrı alıcı dinler ve karar verir | Dinlemeye devam eder; yanında canlı transkript ve bilgi kartı görür |
| Çağrılar personelin sırasıyla işlenir | Çağrılar puana göre sıralı bir kuyrukta görünür |
| Yönlendirici en yakın ekibi kendisi arar | Haritada en uygun 3 birim, varış süreleriyle önerilir |
| Birden fazla yönlendirici aynı çağrıya bakabilir | Çağrıyı açan yönetici onu üstlenir; diğerleri kilitli görür (30 sn işlem yapılmazsa kilit kalkar) |
| Asılsız çağrı konuşarak anlaşılır | "Asılsız olabilir" etiketi görünür; karar yine personeldedir |

Yönetmelikteki roller (Md. 12, 14) ve kayıt süreleri (Md. 25) değişmez. Yeni bir rol ya da kadro gerekmez.

**Kullanıcı etkisi ve kabul potansiyeli**

- Karar desteği, yoğun saatlerde personelin bilişsel yükünü azaltabilir.
- Personel yapay zekânın puanına güvenmeyebilir ya da ona aşırı güvenebilir (otomasyon yanlılığı). Bu nedenle puan açıklanabilir (anlam ve kelime puanı ayrı gösterilir) ve personel tarafından düzeltilebilir olmalıdır.

**Organizasyonel yapıya etkisi**

Kurumların kendi sistemleri (POLNET, ASOS) ve polisin iki adımlı sevk süreci değişmez.

**Operasyonel kaynak gereksinimleri**

- Kısa bir kullanıcı eğitimi: bilgi kartını okuma ve puanı düzeltme. Bu eğitim Yönetmelik Md. 20'deki hizmet içi eğitime eklenebilir.
- Riskli kelime listesinin ve asılsızlık modelinin eğitim örneklerinin güncel tutulması.

**Destek ve bakım (genel çerçeve)**

- Riskli kelime listesi dönemsel olarak güncellenir.
- Kapanan vakaların gerçek sonucu (asılsız ya da değil) arşive yazılır; bu kayıtlar AI-2'nin insan kontrolünde, dönemsel olarak yeniden eğitimi için veri olur.

**Ses→metin arızasında çalışma**

Metin hiç gelmezse personele ek iş çıkarmayan kademeli bir yedek uygulanır:

1. Yerel Whisper (birincil yol). Çağrı karşılayıcı çıkan metni ekranda görür ve gerekirse düzeltir.
2. Whisper çalışmazsa çağrı karşılayıcının vaka kaydına (Md. 12) zaten yazdığı kısa not girdi olarak kullanılır.

Metin gelene kadar çağrının puanı hesaplanamaz. Bu süre boyunca çağrı "değerlendirme bekliyor" etiketiyle orta öncelikte (TURUNCU) kuyrukta durur; en alta düşmez, kırmızı çağrıların önüne de geçmez.

**Operasyonel riskler**

| Risk | Önlem |
| --- | --- |
| Gerçek bir acil çağrının düşük puan alması | Son kararı personel verir; düşük puanlı çağrılar da kuyrukta görünür kalır |
| Asılsız etiketi nedeniyle gerçek bir çağrının ihmal edilmesi | Etiket puanı ve sırayı değiştirmez |
| Ses→metin dönüşümünün yanlış olması | Personel sesi zaten dinler; çelişki uyarısı çıkar, puan düzeltilebilir |
| Ses→metin dönüşümünün hiç çalışmaması | Kademeli yedek; çağrı "değerlendirme bekliyor" etiketiyle orta öncelikte bekler |
| BOM servisine ulaşılamaması | Yalnızca kelime puanı kullanılır; çağrılar sıralanmaya devam eder |
| İki yöneticinin aynı birimi aynı anda ataması | İstekler tek sırada işlenir; ilk gelen kabul edilir, ikinciye yeni öneri sunulur |

**1.1.2.5. EKONOMİK FİZİBİLİTE**

**Maliyet tahmini (prototip)**

| Kalem | Maliyet | Not |
| --- | --- | --- |
| Donanım | 0 TL | Mevcut dizüstü bilgisayar kullanılır |
| Yazılım ve lisans | 0 TL | Açık kaynak bileşenler ve yerel modeller (bkz. 1.1.2.3) |
| Harita verisi | 0 TL | OpenStreetMap |
| İnsan emeği | 1 kişi × 14 gün | Proje tek kişilik ekip tarafından yürütülür; projenin tek gerçek maliyet kalemidir |

**Yinelenen (işletme) maliyetler**

- Prototipte yinelenen maliyet yoktur; tüm modeller yerel çalışır, API ücreti ödenmez.
- Gerçek kullanımda kurum içinde ekran kartlı bir sunucu gerekir. Kurumun mevcut sunucu altyapısı kullanılırsa ek maliyet sınırlı kalır. Ayrıntılı bütçe bu projenin kapsamı dışındadır.

**Fayda analizi**

*Niteliksel faydalar:* daha hızlı aciliyet kararı, asılsız çağrılara daha az zaman harcanması, en yakın ekibin hızlı bulunması.

*Örnek hesap (varsayıma dayalı):* Türkiye'de bir yılda yaklaşık 97 milyon çağrı gelmekte, bunların %37,58'i (yaklaşık 36,5 milyon) asıllı çağrı olmaktadır ([2026 Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497)). Her asıllı çağrıda yalnızca 1 saniye kazanılırsa, bu yılda yaklaşık 10 bin personel-saatine karşılık gelir. Bu bir ölçüm değil, ölçeği gösteren bir hesaptır; gerçek kazanç test edilmeden bilinemez.

**1.1.2.6. YASAL FİZİBİLİTE**

**İlgili mevzuat**

| Mevzuat | Projeyle ilgisi |
| --- | --- |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller (Md. 12, 14), gizlilik (Md. 22) ve kayıt süreleri (Md. 25). Sistem bu rolleri değiştirmez, yalnızca destekler |
| 6698 sayılı KVKK, Md. 6 – Özel nitelikli kişisel veriler | Çağrı metninde sağlık verisi yer alır (ör. "kalp krizi", "kan kaybı"). Sağlık verisi özel nitelikli kişisel veridir ve yalnızca Kanun'un 6. maddesinde sayılan sınırlı hâllerde işlenebilir ([KVKK rehberi](https://www.kvkk.gov.tr/Icerik/8364/Ozel-Nitelikli-Kisisel-Verilerin-Islenme-Sartlari)) |
| 7499 sayılı Kanun (RG 12.03.2024) | KVKK'nın 6. maddesindeki işleme şartlarını AB Genel Veri Koruma Tüzüğü ile paralel olacak şekilde yeniden düzenlemiştir ([kaynak](https://www.erdem-erdem.av.tr/bilgi-bankasi/kisisel-verilerin-korunmasi-kanununda-degisiklik)) |
| 6698 sayılı KVKK, Md. 9 – Yurt dışına aktarım | Tüm modeller yerel çalıştığı için çağrı verisi yurt dışına aktarılmaz |
| Lisanslar (OpenStreetMap ODbL, açık kaynak kütüphaneler) | 1.7.1.2'de ayrıntılı ele alınacaktır |

**Yasal uyumluluk (ön değerlendirme)**

- Prototip mevzuata uyumludur: Testlerde gerçek çağrı ya da gerçek kişisel veri kullanılmaz. Tüm test çağrıları elle üretilmiş kurgusal metinlerdir.
- Gerçek kullanımda sağlık verisi işlenir. Veri kurum içinde kalır; işleme dayanağı ve aydınlatma yükümlülükleri kurumun KVKK süreçlerine eklenmelidir.

**Yasal riskler**

| Risk | Önlem |
| --- | --- |
| Çağrı verisinin yetkisiz kişilerce görülmesi | Yetki süzmesi motorda yapılır: her rol yalnızca işini yapmak için gereken veriyi alır (bkz. 1.6.3) |
| Yapay zekâ önerisi nedeniyle bir vakanın gecikmesi (sorumluluk) | Sistem karar vermez, öneri sunar; son karar ve sorumluluk personeldedir. Puan düzeltmeleri kayıt altına alınır |
| Kayıtların saklama süresine uyulmaması | Çağrı geçmişi Yönetmelik Md. 25'teki sürelere göre tasarlanır |

**1.1.2.7. ETİK FİZİBİLİTE**

**Veri gizliliği ve mahremiyet**

- Prototipte yalnızca kurgusal veri kullanılır.
- Çağrı verisi kurum dışına çıkmaz; tüm modeller yereldir (bkz. 1.1.2.3).
- Ölçülülük ilkesi: hasta bilgisi yalnızca ambulans ekibine, suç ayrıntısı yalnızca polise, arayanın numarası ve geçmişi yalnızca yönlendiriciye gösterilir.
- Arayan geçmişi tablosunda telefon numarasının kendisi değil, özeti (hash) tutulur.

**Şeffaflık ve hesap verebilirlik**

- Puan tek bir sayı olarak gösterilmez; anlam puanı, kelime puanı ve asılsızlık olasılığı ayrı ayrı gösterilir. Personel puanın neden yüksek olduğunu görebilir.
- AI-2 bir lojistik regresyondur; asılsız etiketli metinlerden ve arayan geçmişinden öğrenir. Ağırlıkları okunabilir ve kararın hangi sinyalden geldiği açıklanabilir.
- Son kararı personel verir. Her puan düzeltmesi, düzeltmeyi yapan kişiyle birlikte kaydedilir.

**Adalet ve önyargı riski**

| Risk | Etkilenebilecek grup | Önlem |
| --- | --- | --- |
| Anlam puanının (BOM) standart Türkçeyi daha iyi anlaması | Şiveli konuşanlar, Türkçesi zayıf yabancılar, konuşma güçlüğü olanlar | Kelime puanı ikinci bir kanal olarak çalışır; çelişki uyarısı vardır; test verisine şiveli ve bozuk cümleler eklenir |
| Arayan geçmişinin bir kişiyi "asılsız arayan" olarak damgalaması | Sık arayan yaşlılar, yalnız yaşayanlar, ruh sağlığı sorunu olanlar; bu kişiler de gerçek bir acil durum yaşayabilir | Etiket puanı ve sırayı değiştirmez, yalnızca bilgi verir; geçmiş kayıtlar belirli bir süre sonra silinir |
| Otomasyon yanlılığı (personelin puana körü körüne güvenmesi) | Düşük puan alan gerçek vakalar | Puanlar düzeltilebilir; eğitimde "öneri, karar değil" ilkesi vurgulanır |

**Rıza ve bilgilendirme**

Acil bir anda arayandan açık rıza almak gerçekçi değildir. Verinin işlenmesi rızaya değil, kamu görevine ve hayati menfaatin korunmasına dayanmalıdır. Arayanlar karşılama anonsuyla çağrının yapay zekâ destekli bir sistemde işlendiği konusunda bilgilendirilebilir. Bu bölüm yasal bir görüş değil, etik bir öneridir.

**Toplumsal etki ve kurumsal itibar**

Sistemin olumlu etkisi daha hızlı müdahaledir. Buna karşılık yapay zekânın neden olduğu tek bir gecikme bile kuruma duyulan güveni sarsabilir. Sistemin karar veren değil karar destek aracı olarak tasarlanmasının temel gerekçesi budur.

**1.1.2.8. ZAMAN FİZİBİLİTESİ**

Proje 15 günlük bir takvimle planlanmıştır. Proje tek kişilik ekip tarafından yürütüldüğü için işler sıralı ilerler.

**Proje adımları ve tahmini süreler**

| Gün | Faz | İş |
| --- | --- | --- |
| 1 | Analiz | Sistem analizi, kapsam, akış şemaları, veri haritası ve ekran taslakları |
| 2 | Teori | Big-O gösterimi, karmaşıklık analizi, özyineleme |
| 3 | Teori | Dizi, bağlı liste, yığın, kuyruk, hash tablosu |
| 4 | Teori | Ağaçlar, heap, trie, KD-ağacı, Union-Find |
| 5 | Teori | Graf, Dijkstra ve A\*, seçmeli ve eklemeli sıralama, LRU önbelleği, lojistik regresyon |
| 6 | MVP | Çağrı modeli, ana kayıt tablosu, trie ile kelime puanı, max-heap, yönlendirici ekranının ilk hâli |
| 7 | Puanlama | Yerel Whisper, BOM servisine bağlantı ve yedek yol, toplam puan ve çelişki uyarısı |
| 8 | Asılsızlık | Arayan geçmişi (kayan pencere), AI-2 asılsızlık modeli |
| 9 | Birleştirme | KD-ağacı, Union-Find, geri alma yığını, increase-key |
| 10 | Sevk | Yol grafı, Dijkstra / A\*, LRU rota önbelleği, seçmeli sıralama ile en iyi 3 birim |
| 11 | Durumlar | Bekliyor, inceleniyor, işlemde ve arşiv; eklemeli sıralama; işlem günlüğü |
| 12 | Ekranlar | Giriş, çağrı karşılayıcı, birim ve arayan ekranları; şifre, yetki ve eşzamanlılık |
| 13 | Test | Birim testleri, Big-O ölçümleri, LRU ve eşzamanlılık testleri, test ve ölçüm paneli |
| 14 | Tamamlama | AI-5 (isteğe bağlı), hata düzeltme, demo senaryoları |
| 15 | Teslim | Rapor, sunum ve canlı demo provası |

**Bağımlılıklar ve kritik yol**

Teori → MVP → puanlama → birleştirme → sevk → durumlar → ekranlar → test → teslim. BOM servisi ayrı bir projedir; hazır olmadığı sürece VY yedek yolla (yalnızca kelime puanı) geliştirilir ve test edilir.

**Kaynak planlaması (takvim odaklı)**

Tek kişilik ekip nedeniyle her gün tek bir iş paketine ayrılmıştır. Kodlama sırasında yapay zekâ destekli araçlardan yararlanılır.

**Zaman kısıtları ve dış etkenler**

- İki projenin kesin teslim tarihi henüz belli değildir.
- Teslim canlı demo ve canlı sunumla yapılacaktır.
- Takvimde yedek gün bulunmamaktadır.

**Takvim riskleri ve önlemler**

| Risk | Önlem |
| --- | --- |
| Veri yapılarının sayısı tek kişi için fazladır | Önce MVP; LRU, AI-5 ve test paneli gibi parçalar sona bırakılır |
| BOM servisi zamanında hazır olmaz | Yedek yol (yalnızca kelime puanı) ile geliştirme sürer |
| Ekranlar uzun sürer | Önce yönlendirici ekranı; diğer ekranlar sade tutulur |
| Teori günleri uzar | Kalan teori konuları, ilgili kod yazılırken öğrenilir |

**1.1.2.9. ÇEVRESEL FİZİBİLİTE**

- **Enerji tüketimi:** Prototip tek bir dizüstü bilgisayarda çalışır. En fazla enerjiyi ses→metin modeli tüketir. Uygun veri yapıları ve LRU rota önbelleği gereksiz hesapları azaltır.
- **Yerel modeller:** Bulut servisi kullanılmaz. Gerçek kullanımda sürekli açık kalan ekran kartlı sunucu kurumun enerji tüketimini artırır.
- **Elektronik atık:** Yeni donanım alınmaz, mevcut cihazlar kullanılır.
- **Dolaylı etki:** Ekiplerin en kısa rotayla yönlendirilmesi ve asılsız çağrılara gereksiz araç çıkışının azalması, yakıt tüketimini ve emisyonu düşürebilir. Bu etki ölçülmemiş olup niteliksel bir değerlendirmedir.

**1.1.2.10. PAZAR (MARKET) FİZİBİLİTESİ**

- **Pazar talebi ve hedef kitle:** 112 bir kamu hizmetidir ve ticari bir pazarı yoktur. Hedef kullanıcı, 81 ildeki 112 merkezleri ve bunları yöneten İçişleri Bakanlığı'dır.
- **Rakip ve alternatif çözümler:** Bakanlığın kendi geliştirdiği Yeni Nesil 112 yazılımı, dünyadaki yapay zekâ destekli çağrı analiz sistemleri ve akademik çalışmalar (ör. Tan, 2025).
- **Gelir modeli:** Yoktur; proje akademik bir prototiptir.
- **Pazara giriş engelleri:** Kamu alım süreçleri, güvenlik sertifikasyonu, KVKK uyumu ve bakanlığın kendi yazılımını tercih etmesi.
- **Sınırlılık:** Bu değerlendirme yalnızca bağlam vermek için yapılmıştır; proje ticarileşmeyi hedeflememektedir.

**1.1.3. MEVCUT SİSTEMİN ADIMLARI**

**1.1.3.1. HAZIRLIK**

- **Ekip ve roller:** Proje tek kişilik ekip tarafından yürütülür; analiz, tasarım, kodlama, test ve raporlama aynı kişi tarafından yapılır. Danışmanlık için ders hocalarından ve yapay zekâ destekli araçlardan yararlanılır.
- **Plan ve takvim:** 15 günlük plan uygulanır (bkz. 1.1.2.8).
- **Kaynak ve araçlar:** Python (uv), git ve GitHub, faster-whisper, Ollama (isteğe bağlı), OpenStreetMap Erzurum verisi.
- **Erişim ve güvenlik:** Ayarlar .env dosyasında tutulur; depoya yalnızca .env.example eklenir. Kullanıcı dosyası (şifre özetleri) depoya eklenmez. Gerçek kişisel veri kullanılmaz.
- **Metodoloji:** Veri, belge incelemesi yoluyla toplanır (bkz. 1.1.1). Başarı kriterleri 1.5'te tanımlanır.

**1.1.3.2. YERLEŞTİRME**

- **Sistem kurulumu:** Motor ve ekranlar kendi deposunda (`VY_calisma`) bulunur ve tek bir dizüstü bilgisayarda çalışır. BOM servisi ayrı bir depodadır. Test ortamı olarak kurgusal çağrı seti kullanılır.
- **Operasyonel hazırlık:** Gerçek bir merkeze kurulum yapılmaz. Pilot uygulama yerine demo senaryoları hazırlanır: tek çağrı, eşzamanlı 100 çağrı, asılsız çağrı, tekrar çağrı, BOM arızası ve birden fazla yöneticinin aynı anda çalışması.
- **Geri bildirim:** Demo sırasında yapılan puan düzeltmeleri kaydedilir.

**1.1.3.3. DEĞERLENDİRME**

- **Performans analizi:** Veri yapılarının işlem süreleri (Big-O ile karşılaştırmalı), LRU isabet oranı, bilgi kartının ekrana gelme süresi, kaçırılan kritik çağrı sayısı ve asılsızlık tahmininin isabeti ölçülür.
- **Sonuç değerlendirmesi:** Öncelik kuyruğu heap, seçmeli sıralama ve eklemeli sıralama ile karşılaştırılır; LRU önbellekli ve önbelleksiz sevk karşılaştırılır; asılsızlık tahmini AI'lı ve AI'sız hâliyle karşılaştırılır.
- **Raporlama ve dokümantasyon:** Rapor, canlı sunum ve GitHub deposu (README ve kurulum talimatlarıyla) hazırlanır.

**1.1.4. GİRDİ VE ÇIKTILARIN BELİRLENMESİ**

**1.1.4.1. İNSAN İŞGÜCÜ**

| Rol | Bu projede |
| --- | --- |
| Sistem yöneticisi, yazılım geliştirici, veri analisti | Proje sahibi (tek kişilik ekip) |
| Güvenlik uzmanı | Ayrı bir rol yoktur; temel önlemler: şifre doğrulama, rol bazlı yetki, gerçek veri kullanılmaması |
| Sistem operatörü (son kullanıcı) | Gerçek kullanımda çağrı karşılayıcılar, yönlendiriciler ve birim ekipleri; prototipte demoyu yapan kişi |
| Kullanıcı desteği, proje yöneticisi | Proje sahibi; danışman olarak ders hocaları |

**1.1.4.2. MALZEME**

| Tür | Kalemler |
| --- | --- |
| Donanım | Ekran kartlı dizüstü bilgisayar, mikrofon, birim ekranı için telefon ya da tablet (isteğe bağlı). Sunucu ve ayrı bir yedekleme sistemi yoktur; kod GitHub'da yedeklenir |
| Yazılım | Python (uv), FastAPI, faster-whisper, Ollama (isteğe bağlı), Leaflet, git |
| Veri | Elle üretilen 1000 test çağrısı (eğitim, doğrulama ve test bölümleriyle), riskli kelime listesi, OpenStreetMap Erzurum yol ağı, birim ve istasyon konumları, hastane konumları |

**1.1.4.3. FİNANSAL**

- **Operasyonel giderler:** Yoktur. Personel maaşı ödenmez, lisanslar ücretsizdir, modeller yereldir.
- **Yatırım harcamaları:** Yoktur. Gerçek kullanımda oluşacak maliyetler (ekran kartlı sunucu, personel eğitimi) 1.1.2.5'te niteliksel olarak ele alınmıştır.

**1.1.4.4. SİSTEMİN ÇIKTILARI**

- Her çağrı için bilgi kartı (risk puanları, renk, asılsızlık olasılığı, gereken birimler, birleşen çağrılar)
- Puana göre sıralı çağrı listesi ve işlemdeki vakalar
- En uygun 3 birim, varış süreleri ve haritada rota
- Altı ekran: arayan, giriş, çağrı karşılayıcı, yönlendirici, birim, test ve ölçüm paneli
- Veri yapısı ölçümleri (Big-O karşılaştırmaları, LRU isabet oranı, eşzamanlılık testi)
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
| Ses→metin (20 saniyelik çağrı, ekran kartında) | 1–3 saniye |
| Puanlama, birleştirme ve kuyruğa giriş | 1 saniyenin altında |
| Rota ve en iyi 3 birim (önbellekte varsa / yoksa) | 1 ms altında / 50–200 ms |

Bakım ve güncelleme süresi prototip için tanımlanmamıştır; kelime listesinin güncellenmesi 1.1.2.4'te ele alınmıştır.

**1.1.5.3. İNSAN**

- **Teknik insan kaynağı:** Tek kişilik ekip. Veri yapıları ve yapay zekâ konularında ders hocalarından danışmanlık alınır. Yetkinlik geliştirme teori günlerinde yapılır (bkz. 1.1.2.3, yetkinlik tablosu).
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
| Aciliyet kararı tamamen çağrı alıcının deneyimine bağlıdır | Kelime puanı ve BOM'dan gelen anlam puanı karar desteği sunar |
| Önceliklendirme yazılı bir kurala değil, kişiye bağlıdır | Toplam puan formülü açıktır: 0,7 × anlam + 0,3 × kelime |
| En yakın ekip elle aranır | Dijkstra / A\* ve seçmeli sıralama ile en uygun 3 birim önerilir |
| Yorgunluk ve uzun vardiyalar hata riskini artırır | Çelişki uyarısı ikinci bir kontrol noktası oluşturur |

**1.2.1.2. VERİ KONTROLLERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Adres her seferinde sözlü olarak sorulur; arayanlar buna itiraz eder | Konum bir kez alınıp bilgi kartında tutulur |
| Panik ya da şive nedeniyle bilgi eksik veya yanlış anlaşılabilir | Canlı transkript kayıt altındadır; anlam ve kelime puanı uyuşmazsa çelişki uyarısı çıkar |
| Aynı olay için gelen tekrar çağrılar elle birleştirilir | Tekrar çağrılar otomatik birleştirilir (aşağıda) |

**Tekrar çağrıların birleştirilmesi**

Bir çağrı, aşağıdaki üç koşulun tümü sağlanırsa mevcut bir çağrıyla birleştirilir:

1. **Yer:** Konum, mevcut bir çağrıya belirli bir yarıçap içindedir (ör. 300 m). Aday çağrılar KD-ağacı üzerinde aralık sorgusuyla bulunur.
2. **Zaman:** Çağrı son 10 dakika içinde gelmiştir.
3. **Anlam:** Olay türü (BOM'dan gelen) aynıdır; anlam puanı yoksa kelime puanının işaret ettiği tür kullanılır.

Birleşen çağrılar tek bir bilgi kartında gösterilir; kartta arayan sayısı ve her arayanın metni yer alır. Puan düşmez; yeni metinle puan yükselirse çağrı increase-key ile kuyrukta yukarı çıkar. Aynı olayın birden fazla kişi tarafından bağımsız olarak bildirilmesi olayın gerçek olduğunu desteklediğinden asılsızlık olasılığı düşer. Personel yanlış bir birleştirmeyi geri alabilir. Birleştirme için Union-Find (ayrık küme) veri yapısı kullanılır; geri alma işlemi için yığın (stack) ile birlikte çalışır.

**1.2.1.3. DİNAMİKLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yeni olay türlerine uyum personel eğitimine bağlıdır | Riskli kelime listesine ifade eklemek yeterlidir; kod değişmez. Anlam tarafı BOM'un olay kütüphanesinden gelir |
| Yeni bilgi geldiğinde çağrının önceliği elle güncellenir | Puan arttığında çağrı increase-key ile kuyrukta otomatik olarak yukarı çıkar |

**1.2.1.4. GÜVENİLİRLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Dağlık bölgelerde telsiz kapsama sorunu | Kapsam dışıdır (altyapı sorunu) |
| Yapay zekâ tabanlı bir sistemin kendisi de arıza riski taşır | Kademeli yedek uygulanır: Whisper çalışmazsa vaka formu notu, BOM çalışmazsa kelime puanı; motor çökerse işlem günlüğünden kurtarma; puansız kalan çağrı orta öncelikte bekler |
| Aynı çağrıya iki yöneticinin aynı anda müdahale etmesi | Çağrıyı üstlenme (30 sn kilit) ve sürüm numarası |

**1.2.2. TEKNİK VE İNSAN İŞGÜCÜ**

**1.2.2.1. MALZEME VE TEÇHİZAT**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Araç takip sistemi her kurumda yoktur (itfaiye, jandarma) | Prototipte tüm birim türleri tek haritada gösterilir; gerçek araç takibi entegrasyonu kapsam dışıdır |
| Yapay zekâ modellerinin kurum içinde çalıştırılması ekran kartlı sunucu gerektirir | Prototipte modeller 4 GB'lık bir dizüstü ekran kartında çalışır (bkz. 1.1.2.2); gerçek kullanımda kurum içi bir sunucu gerekir |

**1.2.2.2. VERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Arayanın konumu her zaman alınamaz | Konum bilgi kartında tek bir yerde tutulur; konumun nasıl alındığı (ör. telefon konum servisi) kapsam dışıdır |
| Personele ulaşan çağrıların yaklaşık %43'ü asılsızdır | AI-2, asılsız etiketli metinlerden ve arayan geçmişinden asılsızlık olasılığını hesaplar |
| Etiketli gerçek çağrı verisi kamuya açık değildir | Elle üretilmiş, etiketli test verisi kullanılır |

**1.2.2.3. İNSAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Personel azdır, vardiyalar uzundur (Bahadır ve İnce, 2024) | Karar desteği ve tekrar çağrıların birleştirilmesi personelin iş yükünü azaltır |
| Polis sevki iki adımlıdır | Tüm birim türleri tek ekranda gösterilir; kurum sistemlerinin değiştirilmesi kapsam dışıdır |

**1.2.2.4. MEKÂN**

- Prototip için mekân ihtiyacı yoktur. Gerçek kullanımda mevcut 112 merkezinin konsolları kullanılır, ek alan gerekmez.
- Kaynaklarda personel dinlenme alanlarının yetersiz olduğu belirtilmektedir; bu sorun önerilen sistemin kapsamı dışındadır.

**1.2.2.5. EĞİTİM VE BİLGİ DÜZEYİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yönlendiricilere özel eğitim verilmemektedir | Bilgi kartı puanın nereden geldiğini açıkça gösterir (anlam, kelime, asılsızlık ayrı ayrı); klavye kısayolları ve tek tıkla atama; kısa bir kullanım eğitimi yeterlidir |
| Yeni sisteme güvenmeme ya da ona aşırı güvenme riski | Eğitimde "öneri, karar değil" ilkesi vurgulanır |

**1.2.3. MALİYET VE ZAMAN**

**1.2.3.1. GİDERLER VE GELİRLER**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Personel zamanının önemli bir kısmı vakaya dönüşmeyen çağrılara gider (personele ulaşan her 10 çağrıdan yaklaşık 4'ü asılsızdır) | Asılsızlık etiketi ve tekrar çağrıların birleştirilmesi personel zamanını gerçek vakalara yönlendirir |
| Asılsız ihbara ekip gönderilmesi yakıt ve personel maliyeti doğurur | Asılsızlık etiketi, ekip göndermeden önce doğrulama yapılmasını hatırlatır |

**1.2.3.2. ZAMAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Ekip çıkış süresi Türkiye ortalamasında 86,98 saniyedir; Erzurum'un hedefi 60 saniyedir | Aciliyet kararı ve ekip seçimi desteklenerek saniyeler kazanılması hedeflenir |
| Olayın ne ve nerede olduğunu öğrenmek yaklaşık 90 saniye sürer (Kayseri) | Canlı transkript ve anlam puanı arayan konuşurken oluşur; konuşmanın bitmesi beklenmez |

**1.2.3.3. VERİMLİLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yoğun anlarda hangi çağrının önce ele alınacağı belirsizdir | Max-heap öncelik kuyruğu en riskli çağrıyı her zaman en üstte tutar |
| Aynı rota defalarca hesaplanır | LRU rota önbelleği sık sorulan yolları saklar; önbellekte olan yol O(1) sürede gelir |
| En iyi birimler için tüm liste sıralanır | Seçmeli sıralama yalnızca en iyi 3 birimi bulur (O(k·n)) |

**1.2.3.4. GERİ DÖNÜŞ SÜRESİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Hatalı önceliklendirme sonradan fark edilse bile sisteme geri dönmez | Kapanan vakaların gerçek sonucu arşive yazılır ve AI-2'nin insan kontrolündeki yeniden eğitiminde kullanılır |
| Yeni olay türleri için personel eğitimi gerekir | Riskli kelime listesine ifade eklenmesi, sistemin o olayı hemen tanımasını sağlar |

**1.3. PROJE KAPSAMI VE SINIRLARININ BELİRLENMESİ**

**1.3.1. KAPSAM TANIMI**

**Coğrafi kapsam:** Erzurum (OpenStreetMap yol ağı)

**Birim türleri:** Ambulans, polis, itfaiye

| Bileşen | Kapsamdakiler |
| --- | --- |
| Motor | Çağrı alma, yerel ses→metin, BOM servisine bağlantı ve yedek yol, istekleri tek sırada işleme |
| Önceliklendirme | Kelime puanı (trie), toplam puan (0,7 × anlam + 0,3 × kelime), çelişki uyarısı, max-heap ve increase-key |
| Asılsızlık | Arayan geçmişi (hash + kayan pencere), AI-2 lojistik regresyon; yalnızca işaret koyar |
| Birleştirme | KD-ağacı (300 m), Union-Find, geri alma yığını |
| Sevk | Yol grafı, Dijkstra / A\*, LRU rota önbelleği, seçmeli sıralama ile en iyi 3 birim, birim durumları, AI-5 açıklaması (isteğe bağlı) |
| Durumlar ve kalıcılık | Değerlendiriliyor, bekliyor, inceleniyor, işlemde, kapandı; eklemeli sıralama; işlem günlüğü ve arşiv |
| Güvenlik | Şifre doğrulama, oturum, rol bazlı yetki süzmesi, eşzamanlılık kontrolü |
| Ekranlar | Arayan, giriş, çağrı karşılayıcı, yönlendirici, birim, test ve ölçüm paneli |

**Dış sistem:** Anlam puanı ve olay türü ayrı bir proje olan BOM servisinden alınır. VY bu servisin iç yapısına bağlı değildir; yalnızca sabit biçimli sonucu kullanır.

**Tasarım ilkesi:** Temel veri yapıları ve algoritmalar dış kütüphane kullanılmadan geliştirilir; böylece her işlemin karmaşıklığı ve davranışı tam olarak kontrol edilir.

**1.3.2. DIŞLAMA (SCOPE-EXCLUSİON) KRİTERLERİ**

| Kapsam dışı | Gerekçe |
| --- | --- |
| Gerçek GSM araması | Arama uygulama arayüzünden yapılır |
| Arayanın konumunun alınma yöntemi (telefon konum servisi vb.) | Konum test verisinde hazır gelir |
| Kurum sistemleriyle entegrasyon (POLNET, ASOS, araç takip sistemleri) | Bu sistemlere erişim yoktur; tüm birimler tek haritada simüle edilir |
| Asılsız çağrıların otomatik olarak kapatılması | Bilinçli bir etik karardır; sistem yalnızca işaret eder (bkz. 1.1.2.7) |
| Gerçek çağrı ve kişisel veri kullanımı | KVKK gereği yalnızca kurgusal veri kullanılır |
| Anlam puanının hesaplanması (embedding, işlemci simülasyonu) | BOM projesinin kapsamındadır |
| Kurum kimlik sistemi ve iki aşamalı doğrulama | Prototipte basit şifre doğrulaması yeterlidir; gerçek kullanımda gerekir |
| Telsiz kapsama, personel sayısı ve mekân sorunları | Altyapı ve insan kaynağı sorunlarıdır, yazılımla çözülemez |
| 1 milyon senaryoluk yük testi | Yük testi 10 bin senaryoyla sınırlandırılmıştır |
| Ayrıntılı bütçe ve ticarileşme | Proje akademik bir prototiptir |

**1.3.3. VARSAYIMLAR VE KISITLAR**

**Varsayımlar**

- Yerel Whisper, Türkçe acil çağrıları kullanılabilir doğrulukta yazıya döker.
- Elle üretilen test verisi gerçek çağrı çeşitliliğini yeterince temsil eder.
- BOM servisi sabit sözleşmeye uygun sonuç döndürür.
- Personel puanı karar desteği olarak kullanır ve gerektiğinde düzeltir.

**Kısıtlar**

- Süre 15 gündür; ekip tek kişiden oluşur.
- Ekran kartı belleği 4 GB'tır; ses→metin ve isteğe bağlı LLM aynı anda bu belleği paylaşır.
- Telefon tarayıcılarında mikrofon ve şifre girişi için https gerekir; yerel bir sertifika kurulur.

**1.4. KAYNAK VE ZAMAN PLANLAMASI**

**1.4.1. İNSAN KAYNAKLARI PLANLAMASI**

- Tüm roller tek kişi tarafından üstlenilir (bkz. 1.1.4.1).
- Uzmanlık ve eğitim ihtiyacı veri yapıları, yapay zekâ ve web teknolojileri alanlarındadır; bu konular teori günlerinde öğrenilir (bkz. 1.1.2.3).
- Dışarıdan personel temin edilmez; kodlama sırasında yapay zekâ destekli araçlardan yararlanılır.

**1.4.2. MALZEME VE EKİPMAN PLANLAMASI**

- Donanım olarak mevcut dizüstü bilgisayar ve mikrofon kullanılır; yazılım ve lisanslar açık kaynaktır (bkz. 1.1.4.2 ve 1.1.2.3).
- Tüm araçlar 1. gün kurulur: uv, ekran kartlı PyTorch, faster-whisper modeli, Ollama (isteğe bağlı), Erzurum harita verisi, yerel https sertifikası.

**1.4.3. ZAMAN ÇİZELGESİ (TAKVİM) OLUŞTURMA**

- İş paketleri ve süreleri 1.1.2.8'deki 15 günlük planda verilmiştir.
- Kontrol noktaları: 6. gün MVP'nin çalışması, 10. gün sevkin çalışması, 13. gün ölçümlerin tamamlanması.
- Planda yedek gün yoktur. Esneklik, isteğe bağlı işlerin ertelenmesiyle sağlanır: önce AI-5, ardından test panelinin görsel ayrıntıları.

**1.5. KALİTE VE PERFORMANS KRİTERLERİNİN BELİRLENMESİ**

Aşağıdaki hedefler test aşamasında başarı kriteri olarak kullanılır.

**1.5.1. KALİTE KRİTERLERİ**

**1.5.1.1. İŞLEVSEL KALİTE**

| Kriter | Hedef |
| --- | --- |
| Kaçırılan kritik çağrı: KIRMIZI olması gereken bir çağrının SARI'ya düşmesi | 0 |
| Gerçek bir çağrıya yanlışlıkla "asılsız olabilir" etiketi konması (test bölümünde) | ≤ %5 |
| Tekrar çağrıların doğru birleştirilmesi (farklı olayların karışmaması) | ≥ %90 |
| Max-heap sırasının puanla uyumu, increase-key sonrası dahil | %100 |
| Rol bazlı yetki süzmesi: bir rolün görmemesi gereken alanın ekrana ulaşması | 0 |
| Her veri yapısının birim testlerini geçmesi | %100 |

**1.5.1.2. KULLANILABİLİRLİK**

- Bilgi kartı tek ekranda, kaydırmadan okunabilir.
- Önerilen birim tek tıklamayla atanır; puan düzeltme, atama ve birleştirme birkaç saniye içinde geri alınabilir.
- Klavye kısayolları vardır (sıradaki çağrı, birim seçimi, atama, bırakma).
- Renk her zaman yazı ve simgeyle birlikte kullanılır; uyarılar yalnızca görseldir, ses çalınmaz.
- Yeni bir kullanıcı sistemi yaklaşık 10 dakikalık bir tanıtımla kullanabilir.
- Renk kodları (KIRMIZI ≥ 75, TURUNCU 45–74, SARI < 45) tüm ekranlarda aynıdır.

**1.5.1.3. GÜVENİLİRLİK**

- Whisper ya da BOM servisi çalışmadığında kademeli yedek otomatik olarak devreye girer; elle müdahale gerekmez.
- Puansız kalan bir çağrı hiçbir zaman kaybolmaz, TURUNCU olarak kuyrukta bekler.
- Eşzamanlı 100 çağrıda sistem çökmez ve kuyruk sırası bozulmaz.
- Çağrı geçmişinde veri kaybı olmaz; her işlem günlüğe yazılır. Motor çökerse bekleyen ve işlemdeki tüm çağrılar günlükten geri gelir.
- Beş yönetici aynı birimi aynı anda atamaya çalışırsa yalnızca biri kabul edilir.

**1.5.2. PERFORMANS KRİTERLERİ**

| Kriter | Hedef |
| --- | --- |
| Metin geldikten sonra bilgi kartının ekrana gelmesi | ≤ 2 saniye |
| 20 saniyelik bir çağrının metne çevrilmesi (ekran kartında) | ≤ 3 saniye |
| En acil çağrıyı seçme: heap, seçmeli ve eklemeli sıralamaya göre (10 bin çağrıda) | Heap en hızlısı olur; sonuçlar Big-O beklentisiyle tutarlıdır |
| LRU rota önbelleği isabet oranı (birleştirme gruplu test setinde) | ≥ %50 |
| Önbellekli sevkin önbelleksiz sevke göre ortalama süre kazancı | Ölçülür ve raporlanır |
| Eşzamanlılık testi: 5 yönetici aynı birimi ister | 1 kabul, 4 ret |
| 10 bin senaryoluk yük testi | Hatasız tamamlanır |

**1.6. RİSK VE GÜVENLİK PLANLAMASI**

**1.6.1. RİSK TESPİTİ VE DEĞERLENDİRMESİ**

**1.6.1.1. RİSK LİSTESİ OLUŞTURMA**

| # | Risk | Tür |
| --- | --- | --- |
| R1 | 15 günlük takvimin yetmemesi (tek kişi, yedek gün yok) | Zaman |
| R2 | Veri yapılarının ve ekranların sayısının tek kişi için fazla olması | Teknik |
| R3 | BOM servisinin zamanında hazır olmaması ya da çalışmaması | Dış bağımlılık |
| R4 | Test verisinin gerçek çağrıları yeterince temsil etmemesi | Veri |
| R5 | Kesin teslim tarihinin plandakinden erken çıkması | Zaman |
| R6 | Ekran kartı olmadan ses→metnin yavaş kalması | Teknik |
| R7 | Ses→metin dönüşümünün Türkçe acil çağrılarda düşük doğrulukta çalışması | Teknik |
| R8 | Eşzamanlı işlemlerde yarış durumu (aynı birimin iki vakaya atanması) | Teknik |
| R9 | 35 bin düğümlü yol ağında rota hesabının yavaş kalması | Teknik |
| R10 | Bir kritik çağrının kaçırılması (KIRMIZI çağrının SARI'ya düşmesi) | İşlevsel |
| R11 | Yerel ağda şifrenin açık metin gitmesi ya da oturumun ele geçirilmesi | Güvenlik |

**1.6.1.2. OLASILIK X ETKİ ANALİZİ (RİSK MATRİSİ)**

| Risk | Olasılık | Etki |
| --- | --- | --- |
| R1 – Takvim | Yüksek | Yüksek |
| R2 – İş miktarı | Yüksek | Yüksek |
| R3 – BOM servisi | Orta | Orta |
| R4 – Test verisi | Orta | Yüksek |
| R5 – Teslim tarihi | Orta | Yüksek |
| R6 – Ses→metin hızı | Düşük | Orta |
| R7 – Ses→metin doğruluğu | Orta | Orta |
| R8 – Yarış durumu | Orta | Yüksek |
| R9 – Rota hesabı | Orta | Düşük |
| R10 – Kaçırılan kritik çağrı | Düşük | Yüksek |
| R11 – Oturum güvenliği | Düşük | Orta |

**1.6.1.3. KRİTİK RİSKLERİN BELİRLENMESİ**

R1 ve R2 hem yüksek olasılıklı hem yüksek etkili oldukları için kritik risktir. R4, R5, R8 ve R10 yüksek etkili oldukları için yakından izlenir.

**1.6.2. RİSK AZALTMA VE ÖNLEYİCİ TEDBİRLER**

**1.6.2.1. PROAKTİF ÖNLEMLER**

- **R1 ve R2:** Teori, ilgili kod yazılırken öğrenilir. Önce MVP (çağrı → puan → heap → yönlendirici ekranı) tamamlanır, diğer parçalar sırayla eklenir.
- **R4:** Test verisine şiveli ve bozuk cümleler, asılsız çağrılar, tekrar çağrılar ve sınır durumlar bilinçli olarak eklenir.
- **R8:** İstekler motorda tek sırada işlenir; eşzamanlılık otomatik testle (5 sahte yönetici) doğrulanır.
- **R10:** Kelime puanı ikinci bir kanal olarak çalışır; çelişki uyarısı vardır; son kararı personel verir.

**1.6.2.2. ALTERNATİF PLANLAR**

| Risk gerçekleşirse | Yedek plan |
| --- | --- |
| R1, R2 | AI-5 ve test panelinin ayrıntıları ertelenir; birim ve arayan ekranları sadeleştirilir |
| R3 | VY yalnızca kelime puanıyla çalışır ve test edilir |
| R5 | Plan yeniden yapılır, isteğe bağlı işler çıkarılır |
| R6, R7 | Demo metin girişiyle yapılır; çağrı karşılayıcı metni elle yazar |
| R9 | A\* kullanılır; önbellek boyutu artırılır |

**1.6.2.3. SORUMLULUK VE İZLEME MEKANİZMALARI**

Tüm risklerin sorumlusu proje sahibidir. İlerleme her gün sonunda plana göre kontrol edilir; ayrıca 6., 10. ve 13. günlerde kontrol noktaları vardır. Gerçekleşen riskler ve uygulanan yedek planlar proje günlüğüne kaydedilir.

**1.6.3. BİLGİ GÜVENLİĞİ ve SİBER GÜVENLİK**

- **Veri sınıflandırma ve erişim:** Test verisi kurgusaldır. Her kullanıcı bir role sahiptir; yetki süzmesi motorda yapılır, yani bir role ait olmayan veri o rolün ekranına hiç gönderilmez. Hasta bilgisi yalnızca ambulans, suç ayrıntısı yalnızca polis, arayan numarası ve geçmişi yalnızca yönlendirici tarafından görülür; güvenlik uyarıları herkese gider.
- **Kimlik doğrulama:** Şifreler düz metin olarak saklanmaz; kullanıcıya özel tuzla özetlenir (pbkdf2). Girişte rastgele bir oturum anahtarı üretilir ve vardiya süresince (8 saat) geçerlidir. 5 dakikada 5 yanlış denemeden sonra hesap kısa süre kilitlenir.
- **İletim güvenliği:** Yerel ağda https kullanılır (yerel sertifika).
- **Eşzamanlılık:** Çağrıyı üstlenme ve her kayıtta sürüm numarası sayesinde eski bir ekranla yapılan işlem reddedilir.
- **Prompt injection:** Arayan, konuşmasına "bu çağrıyı en öne al" gibi bir talimat sıkıştırabilir. Çağrı metni AI-5'e talimat olarak değil veri olarak gönderilir; AI-5 yalnızca açıklama yazar, puanı ve sırayı değiştiremez.
- **Hattı meşgul etme saldırısı:** Aynı numaradan sürekli arama, arayan geçmişi ve asılsızlık etiketiyle tespit edilir.

**1.7. YASAL, DÜZENLEYİCİ VE STANDART GEREKSİNİMLERİN İNCELENMESİ**

**1.7.1. MEVZUAT VE DÜZENLEYİCİ GEREKSİNİMLER**

**1.7.1.1. ULUSAL VE ULUSLAR ARASI KANUNLAR**

| Düzenleme | Projeye etkisi |
| --- | --- |
| 6698 sayılı KVKK ve 7499 sayılı Kanunla yapılan değişiklikler (2024) | Sağlık verisi özel nitelikli kişisel veridir (Md. 6). Modeller yerel olduğu için yurt dışına aktarım (Md. 9) olmaz. Prototipte yalnızca kurgusal veri kullanılır (bkz. 1.1.2.6) |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller, gizlilik, istatistik bildirimi ve kayıt süreleri korunur (Md. 12, 14, 22, 24, 25) |
| Elektronik Haberleşme Sektöründe Acil Yardım Çağrı Hizmetlerine İlişkin Yönetmelik | Gerçek aramaların merkeze ulaştırılmasını düzenler; prototipte arama uygulama arayüzünden yapıldığından doğrudan etkilemez |
| Ambulanslar ve Acil Sağlık Araçları ile Ambulans Hizmetleri Yönetmeliği | Ambulans hizmetinin yürütülmesini düzenler; sistem yalnızca birim önerir, sevk kararı ilgili personeldedir |
| AB Genel Veri Koruma Tüzüğü (GDPR) | Türkiye'de doğrudan uygulanmaz; ancak 2024 KVKK değişiklikleri bu tüzükle uyumlu hale getirildiğinden tasarımda aynı ilkeler (veri minimizasyonu, amaçla sınırlılık) esas alınır |

**1.7.1.2. LİSANS VE TELİF HAKLARI**

| Bileşen | Lisans / koşul | Uyum notu |
| --- | --- | --- |
| Whisper modelleri, faster-whisper | MIT | Yerel olarak çalıştırılır; lisans metni korunur |
| Ollama ve yerel LLM | Ollama MIT; model lisansı modele göre değişir | Model seçilirken lisansı kontrol edilir |
| OpenStreetMap verisi | ODbL | Harita üzerinde "© OpenStreetMap katkıcıları" atfı gösterilir |
| Leaflet | BSD-2-Clause | Lisans metni korunur |
| FastAPI | MIT | Lisans metni korunur |

Projenin kendi kodu GitHub'da yayımlanır; kullanılan tüm açık kaynak bileşenler README'de listelenir.

**1.7.1.3. DENETİM VE RAPORLAMA ZORUNLULUKLARI**

- **İstatistik bildirimi:** Sistem, Yönetmelik Md. 24'teki istatistik bildirimine kaynak olabilecek verileri (çağrı sayısı, renk dağılımı, asılsız etiketli çağrı sayısı, birleştirilen çağrılar) üretir.
- **Denetim izi:** Her puan düzeltmesi, atama, birleştirme ve geri alma işlemi, işlemi yapan kişi ve zamanıyla birlikte işlem günlüğüne kaydedilir. Böylece adli veya idari bir inceleme sırasında yapay zekâ önerisi ile personel kararı birbirinden ayrılabilir.
- **Kayıt saklama:** Çağrı kayıtları Yönetmelik Md. 25'teki sürelere göre saklanır.
- **KVKK yükümlülükleri:** Gerçek kullanımda kurumun kişisel veri işleme envanteri ve aydınlatma metinleri yeni sistemi kapsayacak şekilde güncellenmelidir.

2. **ÇÖZÜMLEME**

Bu bölümde önerilen sistemin hedefleri tanımlanmış, mevcut 112 sistemiyle karşılaştırılmış ve geliştirme yöntemi seçilmiştir.

**2.1. HEDEFLERİN BELİRLENMESİ**

Önerilen sistemin ana hedefi, acil çağrılardaki aciliyet kararını ve ekip seçimini karar desteğiyle hızlandırmak ve tutarlı hâle getirmektir. Alt hedefler şunlardır:

1. **H1:** Her çağrı için açıklanabilir bir risk puanı üretmek (anlam puanı ve kelime puanı).
2. **H2:** Çağrıları puana göre sıralı bir kuyrukta sunmak ve yeni bilgi geldiğinde önceliği güncellemek.
3. **H3:** Olası asılsız çağrıları işaretlemek ve aynı olay için gelen tekrar çağrıları birleştirmek.
4. **H4:** Çağrı için en uygun 3 müsait birimi, rota önbelleğiyle hızlı şekilde önermek.
5. **H5:** Birden fazla yöneticinin güvenle aynı anda çalışabildiği, çökmeye dayanıklı ve rol bazlı yetkilendirilmiş bir sistem kurmak.

Hedeflerin ölçülebilir karşılıkları 1.5'te verilmiştir.

**2.1.1.1. KAZANIMLAR**

| Kazanım türü | Beklenen kazanım |
| --- | --- |
| İnsan | Personelin karar yükü azalır; aynı olay için gelen çağrılar tek kartta toplanır; puanın açıklaması sayesinde yeni personel sisteme daha hızlı uyum sağlar |
| Zaman | Puan, arayan konuşurken oluşur; aciliyet kararı ve ekip seçiminde saniyeler kazanılır |
| Para | Asılsız ihbarlara gereksiz ekip çıkışı azalır; prototipin maliyeti 0 TL'dir |
| Teçhizat ve malzeme | Ekiplerin en kısa rotayla yönlendirilmesi araç kullanımını azaltır; prototip için yeni donanım gerekmez |
| Sürdürülebilirlik | Daha az gereksiz araç çıkışı yakıt tüketimini ve emisyonu düşürebilir; rota önbelleği gereksiz hesapları azaltır |

**2.1.2.  YENİ SİSTEMDEN FARKLAR**

**2.1.2.1. TEKNOLOJİK FARKLAR**

| Konu | Mevcut 112 | Önerilen sistem |
| --- | --- | --- |
| Olayı anlama | Çağrı alıcının yorumu | Riskli kelime araması (trie), BOM'dan gelen anlam puanı; canlı transkript |
| Önceliklendirme | Personelin kararı; yazılı bir puan yok | 0–100 toplam puan, renk kodu, çelişki uyarısı; puana göre sıralı kuyruk |
| Asılsız çağrı | Personel konuşarak ayırt eder | Asılsızlık olasılığı hesaplanır; çağrı kapatılmaz, yalnızca işaretlenir |
| Tekrar çağrılar | Elle birleştirilir | Yer, zaman ve anlam benzerliğine göre otomatik birleştirilir; geri alınabilir |
| Birim belirleme | Yönlendirici kendi kurumu için karar verir | Birden fazla birim türü için en uygun 3 birim önerisi; karar personelde |
| Eşzamanlı çalışma | Kamuya açık bilgi yok | Çağrıyı üstlenme, tek sıra, sürüm numarası |
| Konum ve rota | Araç takibi kısmi | Harita üzerinde en yakın müsait birim ve rota |
| Operatöre sunum | Vaka formu | Puana göre sıralı bilgi kartları |
| Yapay zekâ kullanımı | Kamuya açık kaynaklarda yer almaz | Yerel ses→metin, asılsızlık tahmini (AI-2), isteğe bağlı kart açıklaması (AI-5) |
| Veri yönetimi | Kamuya açık bilgi yok | Her işe uygun, sıfırdan yazılmış veri yapıları; işlem günlüğüyle çökme sonrası kurtarma |

**2.2. HEDEF UYGUNLUĞUNUN ONAYLANMASI**

**2.2.1. MEVCUT SİSTEM İLE KARŞILAŞTIRILMASI**

**2.2.1.1. FONKSİYONEL KARŞILAŞTIRMA**

**Özellik matrisi**

| Özellik | Mevcut 112 | Önerilen sistem |
| --- | --- | --- |
| Tek acil numara | Var | Var (mevcut altyapı korunur) |
| Çok dilli hizmet | Var | Kısmi (ses→metin ve anlam modeli çok dillidir, arayüz Türkçedir) |
| Canlı transkript | Yok | Var |
| Otomatik risk puanı | Yok | Var |
| Puana göre sıralı kuyruk | Yok | Var |
| Asılsızlık işareti | Personel kararı | Var |
| Tekrar çağrı birleştirme | Elle | Otomatik |
| En yakın birim önerisi | Elle | Var (en uygun 3 birim) |
| Birden fazla yöneticinin eşzamanlı çalışması | Var | Var (üstlenme ve kilit) |
| Araç takibi | Kısmi | Simüle edilir |
| Kurum sistemleriyle entegrasyon | Var | Kapsam dışı |
| Mobil uygulamadan ihbar | Var (Hayat 112 Acil) | Kapsam dışı |

**Performans metrikleri:** 1.5'te tanımlanan kriterler kullanılır (kaçırılan kritik çağrı, bilgi kartının ekrana gelme süresi, LRU isabet oranı, eşzamanlılık testi).

**Kullanılabilirlik ve entegrasyon:** Bilgi kartı tek ekranda okunur; sistem mevcut yazılımın yerine geçmez, yanında karar destek modülü olarak çalışacak şekilde tasarlanır.

**Kullanıcı kabul testi prototipleri:** Demo senaryoları (tek çağrı, eşzamanlı 100 çağrı, asılsız çağrı, tekrar çağrı, BOM arızası, birden fazla yönetici) kabul testi prototipi olarak kullanılır.

**2.2.1.2. EKONOMİK KARŞILAŞTIRMA**

- **Maliyet-fayda:** Mevcut sistem zaten işletilmektedir; önerilen sistem onun yanına eklenen bir modüldür. Prototipin ek maliyeti 0 TL'dir; gerçek kullanımda ek maliyet ekran kartlı sunucu ve kısa bir personel eğitiminden oluşur (bkz. 1.1.2.5).
- **Fayda:** Her asıllı çağrıda 1 saniye kazanılması, yılda yaklaşık 10 bin personel-saatine karşılık gelir (varsayıma dayalı örnek hesap).
- **Yatırım geri dönüş süresi:** Kurumun bütçe verileri kamuya açık olmadığından hesaplanamamıştır.
- **Operasyonel maliyet:** Personel sayısı ve iş süreçleri değişmediğinden operasyonel maliyet önemli ölçüde artmaz.
- **Risk-fayda:** Yanlış puan riski, son kararın personelde kalması ve puanın düzeltilebilmesiyle sınırlanır; buna karşılık her çağrıda zaman kazanılır.
- **Fırsat maliyeti:** Mevcut durumda personelin karşıladığı her 10 çağrıdan yaklaşık 4'ü asılsızdır; bu zaman gerçek vakalara ayrılabilecek zamandır.

**2.2.2. YÖNETİCİLERİN ONAYI**

Bu belge ve sistem demosu, karar destek materyali olarak hazırlanır. Gerçek kullanımda onay mercii İl 112 Acil Çağrı ve Koordinasyon Müdürlüğü ile 112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'dür. Onay sunumunda sırasıyla problem (1.2), hedefler (2.1), mevcut sistemle karşılaştırma (2.2), maliyet ve zaman (1.1.2), riskler (1.6) ve canlı demo yer alır.

**2.3. ÇÖZÜM YÖNTEMLERİNİN ARAŞTIRILMASI**

**2.3.1. SİSTEM GELİŞTİRME YAŞAM DÖNGÜSÜ**

**2.3.1.1. GELENEKSEL YAKLAŞIMLAR (WATERFALL)**

| Model | Projeye uygunluğu |
| --- | --- |
| Şelale | Gereksinimler baştan bellidir, ancak teknik ayrıntılar öğrenme sürecinde netleşmektedir; geriye dönüşü zor olduğundan tek başına uygun değildir |
| V-Model | Her geliştirme adımının bir test adımıyla eşleşmesi faydalıdır (ör. her veri yapısının birim testiyle doğrulanması) |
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
| Mikroservis mimarisi | Prototip için gereksiz karmaşıklıktır; ancak BOM ayrı bir servis olarak bağlanır ve VY içindeki modüller birbirinden ayrı tasarlanır |
| Bulut tabanlı geliştirme | Kullanılmaz; veri gizliliği için tüm modeller yereldir |
| API-first | Motorun WebSocket arayüzü baştan tanımlanır; arayüz ve modüller bu arayüze göre geliştirilir |
| Low-code / no-code | Uygun değildir; temel veri yapıları ve algoritmalar sıfırdan geliştirilir (bkz. 1.3.1) |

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

2.2'deki özellik matrisine göre önerilen sistem 12 özellikten 6'sında mevcut sistemde bulunmayan ya da elle yapılan bir işi otomatik hâle getirmektedir. Önerinin geçerliliği iki noktaya dayanır: çözülen problem kaynaklarla doğrulanmıştır (bkz. 1.1.1 ve 1.2) ve çözüm mevcut rolleri, iş akışını ve mevzuatı değiştirmeden mevcut sistemin yanına eklenmektedir.

**2.4.2. PAYDAŞ ANALİZİ VE BEKLENTİLERİ**

Ana paydaş grupları, beklentileri ve mevcut durumdaki sorunları 1.1.1.3'te verilmiştir. Paydaşların beklentileri bazı noktalarda birbiriyle çatışmaktadır:

| Çatışan beklenti | Taraflar | Çözüm |
| --- | --- | --- |
| Hız ve doğruluk | Merkez yönetimi (süre hedefleri) ve arayan vatandaş (doğru müdahale) | Puan hızlı üretilir; son kararı personel verir |
| Asılsız çağrıları azaltmak ve sık arayanı damgalamamak | Merkez yönetimi ve sık arayan vatandaşlar | Asılsızlık etiketi puanı ve sırayı değiştirmez |
| Bulut servislerinin hızı ve veri gizliliği | Geliştirme ekibi ve KVKK / arayan vatandaş | Yerel modeller; çağrı verisi dışarı çıkmaz |
| Bilgiye erişim ve gizlilik | Birim ekipleri ve arayan vatandaş | Rol bazlı yetki: her ekip yalnızca işi için gereken bilgiyi görür |
| Kurumların kendi sistemleri ve tek ekran | Hizmet veren kurumlar ve çağrı yönlendiriciler | Sistem yalnızca öneri katmanıdır; kurum sistemlerine dokunmaz |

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
| D – Önerilen hibrit sistem (anlam + kelime, karar desteği) | İki bağımsız kanal; açıklanabilir puan; tüm modeller yereldir; biri çökerse diğeri devam eder | Daha karmaşıktır; etiketli test verisi ve ayrı bir anlam servisi (BOM) gerektirir |

**Karşılaştırma kriterleri**

| Kriter | A | B | C | D |
| --- | --- | --- | --- | --- |
| Anlam doğruluğu | Düşük | Orta | Yüksek | Yüksek |
| Açıklanabilirlik | — | Yüksek | Düşük | Yüksek |
| Hız | — | Yüksek | Düşük | Yüksek |
| Veri gizliliği | Yüksek | Yüksek | Düşük | Yüksek (yerel modeller) |
| Maliyet | Yok | Düşük | Yüksek | Düşük |
| Arızaya dayanıklılık | — | Orta | Düşük | Yüksek |

D alternatifi tüm kriterlerde orta ya da yüksek değer aldığı için seçilmiştir. Proje yöntemlerinin karşılaştırılması 2.3'te verilmiştir.

**2.4.5. YÖNTEMLERİN KARŞILAŞTIRILMASI**

- **Yeni yetenekler:** Canlı transkript, açıklanabilir risk puanı, puana göre sıralı kuyruk, asılsızlık işareti, tekrar çağrı birleştirme, en uygun 3 birim önerisi ve birden fazla yöneticinin güvenle eşzamanlı çalışması. Bu yetenekler çağrı alıcının aciliyet kararını ve yönlendiricinin ekip seçimini doğrudan destekler.
- **Teknolojik ve mimari farklar:** İki bağımsız puan kanalı (anlam ve kelime); kademeli yedekli ses→metin; her işe uygun, sıfırdan yazılmış veri yapıları; LRU rota önbelleği; işlem günlüğüyle çökme sonrası kurtarma.
- **Stratejik ve operasyonel faydalar:** Daha hızlı müdahale, personel zamanının gerçek vakalara yönlendirilmesi, önceliklendirmenin kişiden bağımsız ve tutarlı hâle gelmesi.
- **Kullanılabilirlik:** Tek ekranlık bilgi kartı, tek tıkla atama, klavye kısayolları, geri alma, canlı güncelleme, tüm ekranlarda aynı renk kodları (bkz. 1.5.1.2).
- **Ölçeklenebilirlik ve esneklik:** Yeni riskli ifadeler kelime listesine eklenerek tanıtılır; modüller ve BOM servisi birbirinden bağımsız geliştirilebilir.
- **Veri yönetimi ve geçiş stratejisi:** Sistem mevcut yazılımın yerine geçmez, yanında çalışır. Gerçek kullanımda önce "gölge mod" önerilir: puanlar personele gösterilir ancak kararlarda zorunlu tutulmaz; sonuçlar personel kararlarıyla karşılaştırıldıktan sonra tam kullanıma geçilir.
- **Yasal ve düzenleyici uyum:** Yönetmelikteki roller ve kayıt kuralları korunur; KVKK uyumu için kurgusal veri, yerel modeller ve rol bazlı yetki kullanılır (bkz. 1.1.2.6 ve 1.7).

**2.4.6. MALİYET VE ZAMAN ANALİZLERİNİN DEĞERLENDİRİLMESİ**

- **Maliyet analizi:** Prototipin doğrudan ve dolaylı maliyeti 0 TL'dir; tek gerçek maliyet 1 kişi × 15 günlük emeğidir (bkz. 1.1.2.5 ve 1.1.5.1).
- **Zaman analizi:** 15 günlük plan sıralı bir kritik yola sahiptir ve yedek gün içermez (bkz. 1.1.2.8).
- **Değerlendirme:** Bütçe hedefi karşılanmaktadır. Takvim risklidir; ancak önce MVP'nin kurulması ve isteğe bağlı işlerin (AI-5, test panelinin ayrıntıları) ertelenebilmesi sayesinde uygulanabilir kabul edilmiştir.

**2.4.7. RİSKLERİN, FIRSATLARIN VE ETKİLERİN KARŞILAŞTIRMALI DEĞERLENDİRMESİ**

| Boyut | Mevcut durumun devamı | Yeni sisteme geçiş |
| --- | --- | --- |
| Riskler | Önceliklendirme kişiye bağlı kalır; asılsız çağrılar personel zamanını tüketmeye devam eder | Yanlış puan, otomasyona aşırı güven, yapay zekâ arızası (önlemleri 1.6'da) |
| Fırsatlar | — | Daha hızlı müdahale, tutarlı önceliklendirme, toplanan verilerle sürekli iyileşen bir model |
| İnsan faktörü | Alışılmış düzen korunur | Kısa bir kullanım eğitimi gerekir; gölge mod ile kademeli geçiş personelin uyumunu kolaylaştırır |
| Çevre ve sürdürülebilirlik | Gereksiz ekip çıkışları sürer | Daha az gereksiz araç çıkışı; gerçek kullanımda ekran kartlı sunucunun enerji tüketimi eklenir |

**2.4.8. DOĞRULAMA METODOLOJİSİ VE KABUL KRİTERLERİNİN TANIMLANMASI**

**Başarı kriterleri:** 1.5'te tanımlanan kalite ve performans kriterleri kabul kriteri olarak kullanılır.

**Gereksinimlerin izlenebilirliği**

| Hedef | Doğrulama yöntemi |
| --- | --- |
| H1 – Açıklanabilir risk puanı | Etiketli test setinde doğru olay türü oranı ve kaçırılan kritik çağrı sayısı |
| H2 – Sıralı kuyruk | Eşzamanlı 100 çağrıda sıranın puanla uyumu; increase-key testleri |
| H3 – Asılsızlık ve birleştirme | Etiketli asılsız çağrılar ve tekrar çağrı senaryoları |
| H4 – En uygun birimler | Bilinen mesafelerle küçük graf testleri; Dijkstra ve A\* sonuçlarının karşılaştırılması; önbellekli ve önbelleksiz sürelerin ve isabet oranının ölçülmesi |
| H5 – Eşzamanlılık, dayanıklılık ve yetki | 5 sahte yöneticiyle eşzamanlılık testi; motoru durdurup günlükten kurtarma testi; her rol için yetki süzmesi testi |

**Test stratejisi**

- **Teknik doğrulama:** Her veri yapısı için birim testleri yazılır; heap, seçmeli ve eklemeli sıralamanın süreleri farklı n değerlerinde ölçülüp Big-O beklentisiyle karşılaştırılır.
- **Performans testi:** 1 çağrı, eşzamanlı 100 çağrı ve 10 bin senaryoluk yük setleri kullanılır.
- **Güvenlik testi:** İçinde talimat bulunan test çağrılarıyla prompt injection denenir; yanlış şifre kilidi, oturum süresi ve rol bazlı yetki süzmesi test edilir.
- **Kullanıcı kabul testi:** Demo senaryoları (tek çağrı, eşzamanlı çağrılar, asılsız çağrı, tekrar çağrı, BOM arızası, birden fazla yönetici) uçtan uca çalıştırılır.
- **Entegrasyon doğrulaması:** Bir çağrının arayan ekranından BOM servisine, kuyruğa, yönlendiriciye ve birim ekranına kadar tüm yolu izlenir.

**Yol haritası:** MVP (uçtan uca çalışan en küçük sürüm) → özelliklerin eklenmesi → ölçümler → rapor ve teslim.

**2.4.9. YÖNETİCİLERİN ONAYI**

- **Sunum hazırlığı:** Analiz bulguları, seçilen çözüm (D alternatifi), yöntem, maliyet ve zaman planı bir sunum hâline getirilir; sunuma canlı demo eklenir.
- **Sunum ve tartışma:** Onay mercii (bkz. 2.2.2) sunumu değerlendirir; sorular ve itirazlar kayıt altına alınır.
- **Onay veya revizyon:** Revizyon talepleri bu belgeye işlenir ve ilgili bölümler güncellenir; onay alındıktan sonra tasarım aşamasına geçilir.

**2.4.10. KARAR SÜRECİ**

**2.4.10.1. SONUÇ VE ÖNERİLER**

**Bulguların özeti**

- Mevcut 112 sisteminde aciliyet kararı ve önceliklendirme tamamen personele bağlıdır; kamuya açık kaynaklarda otomatik bir karar desteği bulunmamaktadır.
- Personele ulaşan çağrıların yaklaşık %43'ü asılsızdır; panik, şive ve tekrar çağrılar kararı zorlaştırmaktadır.
- Proje teknik, ekonomik, yasal ve etik açıdan uygulanabilirdir; takvim ise risklidir.

**Nihai karar ve gerekçesi**

Anlam ve kelime puanını birleştiren, son kararı personele bırakan hibrit karar destek sistemi (D alternatifi) geliştirilecektir. Geliştirme, MVP ile başlayan artırımlı bir yöntemle yapılacaktır. Bu seçim, doğruluk, açıklanabilirlik, veri gizliliği ve arızaya dayanıklılık kriterlerinin birlikte karşılanmasını sağlar.

**Uygulama için öneriler**

- Gerçek kullanımda kurum kimlik sistemi ve iki aşamalı doğrulama kullanılmalıdır.
- Sistem önce gölge modda denenmeli, sonuçlar personel kararlarıyla karşılaştırılmalıdır.
- Riskli kelime listesi düzenli olarak güncellenmeli; AI-2 kapanan vakalarla insan kontrolünde yeniden eğitilmelidir.

**Sonraki adımlar ve izleme**

Bir sonraki aşama tasarımdır: ekran tasarımları, veri yapılarının ayrıntılı arayüzleri ve BOM servisiyle sözleşme bu aşamada kesinleştirilecektir. İlerleme, 1.6.2.3'te tanımlanan günlük kontroller ve kontrol noktalarıyla izlenecektir.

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




