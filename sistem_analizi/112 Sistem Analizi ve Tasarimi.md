**sistem analizi ve tasarımı (taslak)**

1. ** PLANLAMA **

   **1.1. mevcut adımların alt adımlarının belirlenmesi ve açıklanması**

   **1.1.1. bilgilerin toplanması **

**1.1.1.1. belge incelemesi**

**112 Acil Çağrı Sistemi için yapılan belge incelemesi**

Mevcut 112 sisteminin işleyişi; mevzuat, il yönergeleri, akademik çalışmalar ve kurum açıklamaları üzerinden incelenmiştir. Merkezlerde görüşme ve gözlem yapılamadığından bu belgeler projenin birincil bilgi kaynağıdır. İnceleme 14 Aralık 2026 tarihinde yapılmıştır.

Aşağıdaki tabloda incelenen belgeler, bakılan bölümler ve belgenin sistemimize katkısı yer almaktadır. Katkı sütunundaki (BOM) ve (VY) etiketleri, bilginin hangi projede kullanılacağını gösterir.

| # | Tür | Belge | Bakılan bölüm / madde | Sistemimize katkısı |
| --- | --- | --- | --- | --- |
| 1 | Mevzuat | [112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği](https://www.memurlar.net/haber/468058/112-acil-cagri-merkezleri-gorev-ve-calisma-yonetmeligi.html) (RG 16.05.2014, sayı 29002) | 27 maddenin tamamı; ayrıntılı olarak Md. 4, 6, 12, 14, 15, 20, 22, 23, 25 | Roller, çağrı akışı, gizlilik ve kayıt kuralları (BOM + VY) |
| 2 | İl yönergesi | [Sivas Valiliği 112 Acil Çağrı Merkezi Müdürlüğü Görev, Yetki ve Çalışma Esasları Yönergesi](https://www.112.gov.tr/kurumlar/112.gov.tr/IcSite/sivas//MEVZUAT/yonerge/yonerge_2023.pdf) (2023) | Dayanak ve tanımlar: acil çağrı yazılımı, araç takip sistemi, çağrı alıcı, çağrı yönlendirici, grup sorumlusu | Yönetmeliğin ilde nasıl uygulandığı; vardiya ve grup yapısı (VY) |
| 3 | Mevzuat | [Elektronik Haberleşme Sektöründe Acil Yardım Çağrı Hizmetlerine İlişkin Yönetmelik](https://www.alomaliye.com/?p=22661) (RG 05.06.2012, sayı 28314) | Kapsam ve işletmeci yükümlülükleri | Aramanın merkeze ulaştığı kanal; arama arayüzümüzün gerçek karşılığı (BOM) |
| 4 | Mevzuat | [Ambulanslar ve Acil Sağlık Araçları ile Ambulans Hizmetleri Yönetmeliği](https://www.resmigazete.gov.tr/eskiler/2025/01/20250108-2.htm) (RG 08.01.2025, sayı 32776) | Tanımlar: Acil Sağlık Otomasyon Sistemi (ASOS), ekip sorumlusu | Ambulans biriminin durum bilgisi (VY) |
| 5 | Mevzuat | 6698 sayılı Kişisel Verilerin Korunması Kanunu | Md. 6: özel nitelikli kişisel veriler (sağlık verisi) | Ses kaydı, metin, konum ve sağlık bilgisinin işlenme kuralları (BOM + VY) |
| 6 | Teşkilat | [112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'nün kuruluşu](https://www.yeniasir.com.tr/gundem/2026/10/31/bakan-ciftci-duyurdu-112-acil-cagri-sisteminde-yeni-donem-basliyor) (Cumhurbaşkanlığı Kararnamesi, 2026) | Bakanlık açıklaması; kararname metni ayrıca incelenmemiştir | Güncel kurum yapısı: il merkezleri valiliğe bağlı il müdürlüklerine dönüştü (BOM + VY) |
| 7 | Akademik | [Bahadır, M. ve İnce, C. (2024). Yeni Nesil 112 Acil Çağrı Merkezleri Projesi ve Bileşenleri Üzerine Bir Değerlendirme. Afet ve Risk Dergisi, 7(2), 525–545](https://dergipark.org.tr/en/download/article-file/3409853) | Çağrı akışı, kullanılan teknoloji, personel görüşmelerinin bulguları (Bitlis örneği) | Mevcut iş akışı ve sorunlar; 1.2 bölümünün ana kaynağı (BOM + VY) |
| 8 | Akademik | [Tan, Ö. (2025). Acil Çağrı Merkezine Gelen Çağrıların Doğal Dil İşleme Yöntemleri ile Sınıflandırılması: Bilecik 112 Acil Çağrı Merkezi Örneği. Yüksek lisans tezi, Bilecik Şeyh Edebali Üniversitesi](https://acikkaynak.bilecik.edu.tr/bitstreams/2524074d-5a1f-4258-a09d-61b01184ca65/download) | Özet, 112 işleyişi bölümü, kullanılan yöntemler | Çağrı metnini yapay zekâ ile sınıflandıran en yakın çalışma; AI-1 ve AI-2 için karşılaştırma tabanı (BOM) |
| 9 | İstatistik | [2026 Cumhurbaşkanlığı Yıllık Programı, Güvenlik Hizmetleri bölümü](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497) (haber aracılığıyla) | 112 çağrı sayısı ve çağrı türü oranları | Asılsızlık tahmininin gerekçesi (BOM + VY) |
| 10 | Kurum açıklaması | Erzurum ve Kayseri 112 merkezlerinin süre açıklamaları ([Erzurum](https://www.mynet.com/acil-cagrilarin-tek-merkezde-toplanmasi-vakalara-mudahaleyi-hizlandirdi-180104886501), [Kayseri](https://www.haberturk.com/kayseri-haberleri/116518192-kayseride-gecen-yil-112ye-gelen-cagrilarin-yuzde-41i-asilsiz-cikti)) | Çağrı karşılama ve ekip çıkış süreleri | Sistemimizin hız hedefi (BOM + VY) |
| 11 | Uygulama | [Hayat 112 Acil mobil ihbar uygulaması](https://www.donanimhaber.com/turkiye-nin-yeni-dijital-ihbar-platformu-hayat-112-acil--205953) (Mayıs 2026) | Bakanlığın tanıtım bilgileri | Uygulamadan arama fikrimizin gerçekteki karşılığı (BOM) |

**Yönetmelikten çıkarılan bulgular**

Yönetmelik, mevcut sistemin en temel belgesidir. İncelenen metin 2014 tarihli ilk hâlidir; sonraki değişiklikler ve 2026 teşkilat düzenlemesi bu metinde yer almamaktadır.

| Madde | Ne düzenliyor | Sistemimizle bağlantısı |
| --- | --- | --- |
| Md. 4 – Tanımlar | Acil çağrı, acil çağrı yazılımı, araç takip sistemi, çağrı alıcı, çağrı yönlendirici, konsol ve operasyon merkezi tanımlanır. "Vaka" ayrıca tanımlanmaz; yalnızca "vaka kaydı" ve "vaka formu" olarak geçer. | Belgelerimizde aynı terimler kullanılacak. "Vaka" tanımını kendimiz yapacağız. |
| Md. 6 – Müdürlüğün görevleri | Çağrıları 24 saat karşılamak, kurumlara yönlendirmek ve koordinasyonu sağlamak. Asılsız ihbarla hattı meşgul edenleri tespit etmek de görevler arasındadır. | Asılsızlık tahmininin mevzuattaki dayanağı. |
| Md. 12 – Çağrı alıcının görevleri | Çağrının acil olup olmadığına karar verir. Acilse vaka kaydı açar, konum sorgular ve çağrıyı ilgili kuruma aktarır. Acil olmayan ya da asılsız çağrıları sonlandırır. | Anlam puanı, kelime puanı ve asılsızlık olasılığı bu karar anını destekler. Karar yine personelde kalır. |
| Md. 14 – Çağrı yönlendiricinin görevleri | Aktarılan çağrıyı gecikmeden karşılar ve aciliyeti değerlendirir. Birden fazla kurum gerekiyorsa koordinasyonu sağlar. En uygun ve en yakın ekibi yönlendirir. | Öncelik kuyruğu, birden fazla birim türü, Dijkstra ile en yakın müsait birim ve AI-5 birim önerisi. |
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
- Projede kullanılacak teknik belgeler (RISC-V komut seti spesifikasyonu, RARS, OpenStreetMap ve Leaflet belgeleri) geliştirme aşamasında incelenecektir.

**1.1.1.2. yüz yüze görüşme**

**112 Acil Çağrı Sistemi için yüz yüze görüşme**

Proje süresince 112 merkezlerinde doğrudan görüşme yapılamamıştır. Bu nedenle bölümde, daha önce yayımlanmış görüşmelerden derlenen bulgular yer almaktadır.

**A. Yayımlanmış görüşmelerden derlenen bulgular**

Aşağıdaki kaynaklarda 112 personeli ve merkez müdürleriyle yapılmış görüşmeler yer almaktadır. Akademik kaynak nitel araştırmaya, diğerleri basına verilen röportajlara dayanır.

| Kaynak | Görüşülen | Yöntem | Öne çıkan bulgular | Sistemimizde karşılığı |
| --- | --- | --- | --- | --- |
| [Bahadır ve İnce (2024), Afet ve Risk Dergisi](https://dergipark.org.tr/en/download/article-file/3409853) | Bitlis 112 merkezinin çağrı karşılama ve çağrı yönlendirme personeli | Nitel araştırma, yarı yapılandırılmış görüşme | Şive ve dil sorunları; panik hâlindeki arayanlar; adresin tekrar tekrar sorulmasına itiraz eden arayanlar; dağlık bölgelerde telsiz kapsama sorunu; personel azlığı ve uzun vardiyalar; yönlendiricilere özel eğitim verilmemesi. Ön çağrı birimi asılsız çağrıları elemekte faydalı bulunmuş, ancak aktarmada süre kaybı olduğu belirtilmiş. | Anlam araması (kelimeler tanınmasa da anlamı bulur), asılsızlık tahmini, bilgi kartı (BOM + VY) |
| [Kayseri 112 merkez müdürü röportajı (2026)](https://www.haberturk.com/kayseri-haberleri/116518192-kayseride-gecen-yil-112ye-gelen-cagrilarin-yuzde-41i-asilsiz-cikti) | Merkez müdürü | Basın röportajı | Çağrı karşılayıcı olayın ne ve nerede olduğunu yaklaşık 90 saniyede öğrenir; toplam 1,5 dakika üst sınır kabul edilir. Yaz aylarında çağrı sayısı artar. Bazı vatandaşlar bilgi danışmak için arar. | Hız hedefi, yük testi (VY) |
| [Kayseri 112 personel ve müdür açıklamaları (2025)](https://www.trthaber.com/haber/turkiye/112ye-duduklu-tencerenin-nasil-acilacagini-sordular-907618.html) | Merkez müdürü ve çağrı karşılayıcılar | Basın röportajı | Gereksiz arayanlara 1.500 TL, asılsız ihbarda bulunanlara 15.000 TL idari para cezası uygulanır. Personel gereksiz çağrı örnekleri vermiştir (asansör gelmiyor diye polis istemek gibi). | Olay kütüphanesindeki "asılsız" sınıfı örnekleri (BOM) |
| [Erzurum 112 merkezi açıklaması](https://www.mynet.com/acil-cagrilarin-tek-merkezde-toplanmasi-vakalara-mudahaleyi-hizlandirdi-180104886501) | Merkez yetkilileri | Basın açıklaması | Ekibin ihbarı alıp binadan çıkış süresi 80 saniyeye düşmüştür. Türkiye ortalaması 86,98 saniye, Erzurum hedefi 60 saniyedir. | Sistemin hız hedefi (BOM + VY) |
| [İstanbul 112 merkez müdürü](https://www.sozcu.com.tr/vali-yerlikaya-112-acil-cagri-merkezine-gelen-cagrilarin-yuzde-55i-asilsiz-wp6670067) | Merkez müdürü | Video açıklama | Günde yaklaşık 55 bin çağrı gelir; yılın ilk sekiz ayındaki çağrıların yaklaşık yüzde 55'i asılsızdır. | Eşzamanlı çağrı yükü, asılsızlık tahmini (VY) |
| [Tunceli 112 merkez müdürü](https://www.sozcu.com.tr/turkiye-de-ilk-olabilir-gelmeyen-o-telefon-birincilige-yukseltti-p284816) | Merkez müdürü | Basın röportajı | Yılda 86.294 çağrı 22 personelle karşılanır; en çok yardım istenen alan sağlıktır. | Küçük il ölçeğinde personel/çağrı oranı (VY) |
| [Sivas 112 eğitim sorumlusu](https://www.hurriyet.com.tr/haberleri/gereksiz-ve-asilsiz-cagrilar) | Eğitim sorumlusu | Basın röportajı | Panik hâlindeki bir çocuk "burada çok ölü var" diye aramış; personel olayı ve yerini sorgulayarak doğrulamak zorunda kalmıştır. | Çelişki uyarısı: anlam ve kelime puanı uyuşmadığında operatör uyarılır (BOM + VY) |

Bu görüşmelerden çıkan ortak sonuç: Çağrının anlaşılması ve önceliklendirilmesi tamamen personelin deneyimine bağlıdır. Panik, şive ve asılsız çağrılar bu kararı zorlaştırmaktadır.

**1.1.1.3. PAYDAŞ GÖRÜŞMESİ**

Paydaşlarla doğrudan görüşme yapılmamıştır. Paydaş analizi, 1.1.1.1 ve 1.1.1.2'de incelenen kaynaklardan (Yönetmelik, Bahadır ve İnce 2024, merkez müdürlerinin açıklamaları) derlenmiştir.

| Grup | Paydaş | Beklentisi / sorunu | Sistemimizde karşılığı |
| --- | --- | --- | --- |
| İç | Çağrı alıcı | Çağrının aciliyetine hızlı karar vermek (Md. 12); panik, şive ve asılsız çağrılar kararı zorlaştırıyor | Anlam ve kelime puanı, asılsızlık etiketi |
| İç | Çağrı yönlendiriciler (sağlık, emniyet, itfaiye vb.) | En uygun ve en yakın ekibi seçmek, kurumlar arası koordinasyon (Md. 14); polis sevki iki adımlı | Öncelik kuyruğu, en yakın birim (Dijkstra), AI-5 önerisi |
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

Önerilen sistem personelin yerini almaz, karar destek aracı olarak çalışır. Çağrı metninden anlam puanı, kelime puanı ve asılsızlık olasılığı hesaplanır; çağrılar puana göre sıralanır ve en yakın müsait birim önerilir. Son kararı personel verir ve puanı düzeltebilir. Yönetmelikteki roller ve iş akışı değişmez.

**Hedef ile çözümün tutarlılığı**

| Hedef | Çözümdeki karşılığı |
| --- | --- |
| Aciliyet kararını hızlandırmak | Anlam ve kelime puanı, bilgi kartı |
| Yoğun anda doğru çağrıyı öne almak | Max-heap öncelik kuyruğu, increase-key |
| Asılsız çağrıya harcanan zamanı azaltmak | Asılsızlık etiketi (çağrıyı kapatmaz) |
| En yakın ekibi hızlı bulmak | Harita, Dijkstra / A\* |
| Hesabı hızlı ve verimli yapmak | Benzerlik hesabını hızlandıran, işlemciye özel olarak eklenen komutlar |

**Varsayımlar**

- Ses→metin dönüşümü (Groq Whisper) Türkçe acil çağrılarda kullanılabilir doğrulukta çalışır; çalışmazsa önce yerel Whisper'a, o da çalışmazsa personelin vaka formuna yazdığı nota geçilir.
- Elle üretilen olay örnekleri ve test çağrıları gerçek çağrı çeşitliliğini yeterince temsil eder.
- Personel, yapay zekânın önerdiği puanı karar destek olarak kabul eder.

**Fayda mantığı (ön analiz)**

Aciliyet kararı ve ekip seçimi saniyeler kısalırsa ekip çıkış süresi de kısalır. Asılsız çağrıların işaretlenmesi personelin dikkatini gerçek vakalara yöneltir.

**1.1.2.2. TEKNİK FİZİBİLİTE**

**Mevcut altyapıya genel bakış**

112 merkezleri İçişleri Bakanlığı'nın geliştirdiği Yeni Nesil 112 yazılımıyla çalışır; kurumların kendi sistemleri de bu yazılımın yanında çalışır (EGM'de POLNET, sağlıkta ASOS). Önerilen sistem bu altyapının yerine geçmez; tek bir dizüstü bilgisayarda çalışan bağımsız bir prototip olarak tasarlanmıştır.

**Donanım ve ağ gereksinimleri (ön değerlendirme)**

- Sunucu tarafı (FastAPI ve WebSocket servisi), yerel embedding modeli ve işlemci simülatörü sıradan bir dizüstü bilgisayarda çalışabilir.
- İnternet yalnızca Groq API (ses→metin ve LLM) ve harita verisinin bir kez indirilmesi için gereklidir.
- Özel donanım gerekmez; işlemciye eklenecek özel komutlar gerçek bir çipte değil, simülatörde çalışır.

*Not:* Prototipte ses→metin ve LLM için Groq kullanılmaktadır. Gerçek kullanımda bu servisler kurum içinde çalışan yerel modellere taşınmalıdır; bu durumda internet bağımlılığı kalkar, ancak GPU'lu bir sunucu gerekir.

**Yazılım entegrasyon noktaları**

| Bağlantı | Yöntem | Not |
| --- | --- | --- |
| Arayüz ↔ motor | WebSocket | Canlı transkript ve kuyruk güncellemesi |
| Motor → Groq Whisper / LLM | HTTPS API | Dış servis, internet gerekir |
| Motor → BOM simülatörü | Python çağrısı | Anlam puanı simülatörde hesaplanır |
| BOM → VY | Ortak çağrı modeli | {gereken\_birimler, anlam\_risk\_puani, arama\_metni} |
| VY → harita | OpenStreetMap verisi | Graf bir kez kurulur |
| 112 ve kurum sistemleri | — | Kapsam dışı |

**Veri yönetimi (ön taslak)**

Kalıcı bir veritabanı kullanılmaz. Veriler bellekteki kendi veri yapılarımızda tutulur (kuyruk, heap, hash tabloları, graf). Olay kütüphanesi ve test çağrıları JSON dosyalarında saklanır.

**Performans ve ölçeklenebilirlik**

- Hedef yük setleri: 1 çağrı, eşzamanlı 100 çağrı, 10 bin sentetik senaryo.
- Darboğaz riski: Python simülatörü yavaştır; gerçek embedding'in yüzlerce boyutu simülatörde ağır kalabilir. Simülatörde kullanılacak vektör boyutu henüz belirlenmemiştir.
- Büyük ölçeklenebilirlik bu prototipin hedefi değildir.

**Felaket kurtarma ve süreklilik (teknik hazırlık)**

| Arıza | Yedek çözüm |
| --- | --- |
| Ses→metin çalışmıyor | Kademeli yedek: önce yerel Whisper, sonra personelin vaka formuna yazdığı not. Bu sürede çağrı "değerlendirme bekliyor" etiketiyle orta öncelikte (TURUNCU) bekler |
| AI-1 (anlam araması) çalışmıyor | Yalnızca kelime puanı kullanılır; iki ayrı puanın gerekçelerinden biri budur |
| AI-5 (LLM) çalışmıyor | Birim önerisi verilmez, yönetici birimi kendisi seçer |
| İnternet yok | Yerel modeller ve önceden indirilmiş harita çalışmaya devam eder; Groq servisleri devre dışı kalır |

**1.1.2.3. TEKNOLOJİK FİZİBİLİTE**

**Seçilen teknolojiler ve alternatifleri**

| İhtiyaç | Seçim | Değerlendirilen alternatif | Gerekçe |
| --- | --- | --- | --- |
| Ses→metin | Groq Whisper (large-v3 / turbo) | Yerel Whisper, Azure Speech | Kredi kartı gerektirmeyen ücretsiz katman, kurulum gerektirmez; yerel Whisper ve vaka formu notu yedektir |
| Anlam araması (AI-1) | bge-m3 (yerel, çok dilli embedding) + boyut indirgeme | multilingual-E5 (small/base), API tabanlı embedding | Ekip daha önce kullanmış ve Türkçede yeterli bulmuştur; internetsiz çalışır |
| LLM (AI-3 kod üretimi, AI-5 birim önerisi) | Groq üzerindeki açık modeller | Yerel LLM | Hızlı ve ücretsiz katmanı vardır; yerel LLM dizüstünde çok yavaştır |
| Backend / motor | Python, FastAPI + WebSocket | Node.js | Simülatör ve yapay zekâ kodu da Python'dadır; tek dil |
| Harita | OpenStreetMap + Leaflet | Google Maps | Açık veri, ücretsiz, Erzurum yol ağı indirilebilir |
| Komut seti tabanı | RISC-V (RARS ile doğrulama) | x86, MIPS | Açık standarttır ve yeni komut eklenmesine izin verir |
| Veri yapıları | Sıfırdan Python | Hazır kütüphaneler | Her işlemin karmaşıklığı ve davranışı tam olarak kontrol edilir (bkz. 1.3.1, tasarım ilkesi) |

*Not:* Groq, prototipin hızlı ve ücretsiz geliştirilmesi için seçilmiştir. Çağrı sesi ve metni kişisel veri ve sağlık verisi içerdiğinden, gerçek kullanımda bu veriler üçüncü taraf bir servise gönderilmemelidir. Asıl kapsamda ses→metin yerel bir Whisper uygulamasına (ör. faster-whisper), birim önerisi (AI-5) ise yerel bir LLM'e (ör. Ollama) taşınmalıdır. AI-3 çağrı verisi içermediği için bu kısıtlamadan etkilenmez.

**Embedding boyutu ve simülatör**

bge-m3 1024 boyutlu vektör üretir. Embedding gerçek işlemcide (motor katmanında) hesaplanır; yalnızca benzerlik hesabı ve skor assembly'ye çevrilip simülatörde çalışır. Simülatörün hızlı çalışabilmesi için vektör boyutu küçültülür (ör. 128); kesin boyut, tam boyutla aynı olayı bulma oranı ölçülerek seçilir. Mimari karşılaştırmada ölçüt, simülatörün gerçek çalışma süresi değil, çevrim sayısıdır.

**Mevcut yetkinlik ve eğitim ihtiyacı**

| Alan | Durum | İhtiyaç |
| --- | --- | --- |
| Python, git, bge-m3 | Var | — |
| RISC-V assembly, pipeline, dallanma tahmini | Öğreniliyor | BOM projesinden önce tamamlanmalı |
| PCA, lojistik regresyon, LLM API | Yeni | AI teorisi oturumu |
| FastAPI/WebSocket, Leaflet | Yeni | Kodlama aşamasında öğrenilecek |

**Tedarikçi durumu ve riskler**

- Groq'un ücretsiz katmanında Whisper için sınırlar dakikada 20 istek, günde 2.000 istek ve saatte 7.200 ses saniyesidir ([Groq rate limits](https://console.groq.com/docs/rate-limits)). Bu nedenle eşzamanlı 100 çağrı ve 10 bin senaryoluk yük testleri ses ile değil, metin girişiyle yapılır; ses canlı demoda kullanılır.
- 10 bin senaryo simülatörden geçirilmez; yük testleri Python referans hesabıyla yapılır, simülatör demo çağrısında ve örneklem ölçümlerinde kullanılır.
- Groq'un sınırları ve modelleri değişebilir; tek tedarikçiye bağımlılık bir risktir. Yedekler: yerel Whisper ve personelin vaka formu notu.

**Lisans ve maliyet**

Kullanılan tüm bileşenler açık kaynak ya da ücretsiz katmandadır; lisans maliyeti 0 TL'dir. Lisans koşulları 1.7.1.2'de ayrıntılı incelenecektir.

**1.1.2.4. OPERASYONEL FİZİBİLİTE**

**İş akışı ve süreç değişiklikleri**

| Mevcut adım | Sistemle birlikte |
| --- | --- |
| Çağrı alıcı dinler ve karar verir | Dinlemeye devam eder; yanında canlı transkript ve bilgi kartı görür |
| Çağrılar personelin sırasıyla işlenir | Çağrılar puana göre sıralı bir kuyrukta görünür |
| Yönlendirici en yakın ekibi kendisi arar | Haritada en yakın müsait birim önerilir |
| Asılsız çağrı konuşarak anlaşılır | "Asılsız olabilir" etiketi görünür; karar yine personeldedir |

Yönetmelikteki roller (Md. 12, 14) ve kayıt süreleri (Md. 25) değişmez. Yeni bir rol ya da kadro gerekmez.

**Kullanıcı etkisi ve kabul potansiyeli**

- Karar desteği, yoğun saatlerde personelin bilişsel yükünü azaltabilir.
- Personel yapay zekânın puanına güvenmeyebilir ya da ona aşırı güvenebilir (otomasyon yanlılığı). Bu nedenle puan açıklanabilir (anlam ve kelime puanı ayrı gösterilir) ve personel tarafından düzeltilebilir olmalıdır.

**Organizasyonel yapıya etkisi**

Kurumların kendi sistemleri (POLNET, ASOS) ve polisin iki adımlı sevk süreci değişmez.

**Operasyonel kaynak gereksinimleri**

- Kısa bir kullanıcı eğitimi: bilgi kartını okuma ve puanı düzeltme. Bu eğitim Yönetmelik Md. 20'deki hizmet içi eğitime eklenebilir.
- Olay kütüphanesinin güncel tutulması: yeni olay türleri ve asılsız çağrı örnekleri.

**Destek ve bakım (genel çerçeve)**

- Olay kütüphanesi ve riskli kelime listesi dönemsel olarak güncellenir.
- Personelin yaptığı puan düzeltmeleri kaydedilir; bu kayıtlar AI-2 lojistik regresyonun yeniden eğitimi için veri olur.

**Ses→metin arızasında çalışma**

Metin hiç gelmezse personele ek iş çıkarmayan kademeli bir yedek uygulanır:

1. Groq Whisper (birincil yol).
2. Groq'a ulaşılamazsa yerel Whisper otomatik devreye girer.
3. İkisi de çalışmazsa, çağrı alıcının vaka kaydına (Md. 12) zaten yazdığı kısa not girdi olarak kullanılır.

Metin gelene kadar çağrının puanı hesaplanamaz. Bu süre boyunca çağrı "değerlendirme bekliyor" etiketiyle orta öncelikte (TURUNCU) kuyrukta durur; en alta düşmez, kırmızı çağrıların önüne de geçmez.

**Operasyonel riskler**

| Risk | Önlem |
| --- | --- |
| Gerçek bir acil çağrının düşük puan alması | Son kararı personel verir; düşük puanlı çağrılar da kuyrukta görünür kalır |
| Asılsız etiketi nedeniyle gerçek bir çağrının ihmal edilmesi | Etiket puanı ve sırayı değiştirmez |
| Ses→metin dönüşümünün yanlış olması | Personel sesi zaten dinler; çelişki uyarısı çıkar, puan düzeltilebilir |
| Ses→metin dönüşümünün hiç çalışmaması | Kademeli yedek; çağrı "değerlendirme bekliyor" etiketiyle orta öncelikte bekler |
| Groq erişiminin kesilmesi | Yerel Whisper kullanılır; birim önerisi (AI-5) devre dışı kalır, birimi personel seçer |

**1.1.2.5. EKONOMİK FİZİBİLİTE**

**Maliyet tahmini (prototip)**

| Kalem | Maliyet | Not |
| --- | --- | --- |
| Donanım | 0 TL | Mevcut dizüstü bilgisayar kullanılır |
| Yazılım ve lisans | 0 TL | Açık kaynak bileşenler ve Groq ücretsiz katmanı (bkz. 1.1.2.3) |
| Harita verisi | 0 TL | OpenStreetMap |
| İnsan emeği | 1 kişi × 14 gün | Proje tek kişilik ekip tarafından yürütülür; projenin tek gerçek maliyet kalemidir |

**Yinelenen (işletme) maliyetler**

- Prototipte yinelenen maliyet yoktur; ücretsiz katman sınırları içinde kalınır.
- Gerçek kullanımda ücretsiz katman yetmez. Groq'un ücretli tarifesinde Whisper turbo ses saati başına 0,04 $'dır ([kaynak](https://spokenly.app/blog/free-speech-to-text-apis)).
- *Not:* Asıl kapsamda veriler dışarı gönderilmeyeceğinden (bkz. 1.1.2.3) API maliyeti yerine kurum içinde GPU'lu bir sunucu maliyeti oluşur. Kurumun mevcut sunucu altyapısı kullanılırsa ek maliyet sınırlı kalır. Ayrıntılı bütçe bu projenin kapsamı dışındadır.

**Fayda analizi**

*Niteliksel faydalar:* daha hızlı aciliyet kararı, asılsız çağrılara daha az zaman harcanması, en yakın ekibin hızlı bulunması.

*Örnek hesap (varsayıma dayalı):* Türkiye'de bir yılda yaklaşık 97 milyon çağrı gelmekte, bunların %37,58'i (yaklaşık 36,5 milyon) asıllı çağrı olmaktadır ([2026 Yıllık Programı](https://www.ensonhaber.com/112-acil-cagri-merkezleri-bir-yilda-97-milyon-kez-arandi-h1483497)). Her asıllı çağrıda yalnızca 1 saniye kazanılırsa, bu yılda yaklaşık 10 bin personel-saatine karşılık gelir. Bu bir ölçüm değil, ölçeği gösteren bir hesaptır; gerçek kazanç test edilmeden bilinemez.

**1.1.2.6. YASAL FİZİBİLİTE **

**İlgili mevzuat**

| Mevzuat | Projeyle ilgisi |
| --- | --- |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller (Md. 12, 14), gizlilik (Md. 22) ve kayıt süreleri (Md. 25). Sistem bu rolleri değiştirmez, yalnızca destekler |
| 6698 sayılı KVKK, Md. 6 – Özel nitelikli kişisel veriler | Çağrı metninde sağlık verisi yer alır (ör. "kalp krizi", "kan kaybı"). Sağlık verisi özel nitelikli kişisel veridir ve yalnızca Kanun'un 6. maddesinde sayılan sınırlı hâllerde işlenebilir ([KVKK rehberi](https://www.kvkk.gov.tr/Icerik/8364/Ozel-Nitelikli-Kisisel-Verilerin-Islenme-Sartlari)) |
| 7499 sayılı Kanun (RG 12.03.2024) | KVKK'nın 6. maddesindeki işleme şartlarını AB Genel Veri Koruma Tüzüğü ile paralel olacak şekilde yeniden düzenlemiştir ([kaynak](https://www.erdem-erdem.av.tr/bilgi-bankasi/kisisel-verilerin-korunmasi-kanununda-degisiklik)) |
| 6698 sayılı KVKK, Md. 9 – Yurt dışına aktarım | Groq yurt dışında bulunan bir servistir. Gerçek çağrı sesinin Groq'a gönderilmesi yurt dışına veri aktarımı sayılır ve bu maddenin şartlarına tabidir |
| Lisanslar (OpenStreetMap ODbL, açık kaynak kütüphaneler) | 1.7.1.2'de ayrıntılı ele alınacaktır |

**Yasal uyumluluk (ön değerlendirme)**

- Prototip mevzuata uyumludur: Testlerde gerçek çağrı ya da gerçek kişisel veri kullanılmaz. Tüm test çağrıları ve olay örnekleri elle üretilmiş kurgusal metinlerdir; bu nedenle Groq'a gönderilen verilerde kişisel veri bulunmaz.
- Gerçek kullanım şarta bağlıdır: Sistem gerçek çağrılarla kullanılırsa sağlık verisi işlenir ve yurt dışına aktarım sorunu doğar.

*Not:* Bu nedenle asıl kapsamda ses→metin ve LLM servisleri kurum içinde çalışan yerel modellere taşınmalıdır (bkz. 1.1.2.3).

**Yasal riskler**

| Risk | Önlem |
| --- | --- |
| Gerçek çağrı verisinin yurt dışındaki bir servise gönderilmesi | Prototipte yalnızca kurgusal veri kullanılır; gerçek kullanımda yerel modeller |
| Yapay zekâ önerisi nedeniyle bir vakanın gecikmesi (sorumluluk) | Sistem karar vermez, öneri sunar; son karar ve sorumluluk personeldedir. Puan düzeltmeleri kayıt altına alınır |
| Kayıtların saklama süresine uyulmaması | Çağrı geçmişi Yönetmelik Md. 25'teki sürelere göre tasarlanır |

**1.1.2.7. ETİK FİZİBİLİTE **

**Veri gizliliği ve mahremiyet**

- Prototipte yalnızca kurgusal veri kullanılır.
- Gerçek kullanımda çağrı verisi kurum dışına çıkmamalıdır (yerel modeller, bkz. 1.1.2.3).
- Arayan geçmişi tablosunda telefon numarasının kendisi değil, özeti (hash) tutulur.

**Şeffaflık ve hesap verebilirlik**

- Puan tek bir sayı olarak gösterilmez; anlam puanı, kelime puanı ve asılsızlık olasılığı ayrı ayrı gösterilir. Personel puanın neden yüksek olduğunu görebilir.
- AI-2 bir lojistik regresyondur; ağırlıkları okunabilir ve kararın hangi sinyalden geldiği açıklanabilir.
- Son kararı personel verir. Her puan düzeltmesi, düzeltmeyi yapan kişiyle birlikte kaydedilir.

**Adalet ve önyargı riski**

| Risk | Etkilenebilecek grup | Önlem |
| --- | --- | --- |
| Embedding modelinin standart Türkçeyi daha iyi anlaması | Şiveli konuşanlar, Türkçesi zayıf yabancılar, konuşma güçlüğü olanlar | Kelime puanı ikinci bir kanal olarak çalışır; çelişki uyarısı vardır; test verisine şiveli ve bozuk cümleler eklenir |
| Arayan geçmişinin bir kişiyi "asılsız arayan" olarak damgalaması | Sık arayan yaşlılar, yalnız yaşayanlar, ruh sağlığı sorunu olanlar; bu kişiler de gerçek bir acil durum yaşayabilir | Etiket puanı ve sırayı değiştirmez, yalnızca bilgi verir; geçmiş kayıtlar belirli bir süre sonra silinir |
| Otomasyon yanlılığı (personelin puana körü körüne güvenmesi) | Düşük puan alan gerçek vakalar | Puanlar düzeltilebilir; eğitimde "öneri, karar değil" ilkesi vurgulanır |

**Rıza ve bilgilendirme**

Acil bir anda arayandan açık rıza almak gerçekçi değildir. Verinin işlenmesi rızaya değil, kamu görevine ve hayati menfaatin korunmasına dayanmalıdır. Arayanlar karşılama anonsuyla çağrının yapay zekâ destekli bir sistemde işlendiği konusunda bilgilendirilebilir. Bu bölüm yasal bir görüş değil, etik bir öneridir.

**Toplumsal etki ve kurumsal itibar**

Sistemin olumlu etkisi daha hızlı müdahaledir. Buna karşılık yapay zekânın neden olduğu tek bir gecikme bile kuruma duyulan güveni sarsabilir. Sistemin karar veren değil karar destek aracı olarak tasarlanmasının temel gerekçesi budur.

**1.1.2.8. ZAMAN FİZİBİLİTESİ **

Proje 15 günlük bir takvimle planlanmıştır. Proje tek kişilik ekip tarafından yürütüldüğü için işler sıralı ilerler.

**Proje adımları ve tahmini süreler**

| Gün | Faz | İş |
| --- | --- | --- |
| 1 | Analiz | Sistem analizi, kapsam ve gereksinimlerin belirlenmesi |
| 2 | Teori | RISC-V temelleri, komut formatları, dallanma ve döngüler, fonksiyonlar ve yığın |
| 3 | Teori | RISC ve CISC, kontrol birimi, performans denklemi ve Amdahl yasası |
| 4 | Teori | Tek ve çok çevrimli veri yolu, 5 aşamalı pipeline, hazard'lar, forwarding |
| 5 | Teori | Dallanma tahmini, cache, kesmeler, superscalar ve SIMD; mimari değişiklik kararı |
| 6 | Teori | Veri yapıları (heap, hash, trie, graf, Dijkstra, A\*, KD-ağacı) ve yapay zekâ (embedding, lojistik regresyon, LLM ile kod üretimi) |
| 7 | Ortak parçalar | Çağrı modeli, olay kütüphanesi, elle üretilen test verisi, motor iskeleti |
| 8 | VY projesi | Kuyruk, ring buffer, trie/hash, kelime puanı, max-heap ve increase-key |
| 9 | VY projesi | Graf, Dijkstra/A\*, KD-ağacı, OpenStreetMap Erzurum haritası |
| 10 | VY projesi | Yönetici arayüzü, bilgi kartı, atama kuralı, testler ve Big-O analizi |
| 11 | BOM projesi | Assembler, Harvard bellek, tek çevrimli işlemci, RARS ile doğrulama |
| 12 | BOM projesi | 5 aşamalı pipeline, hazard tespiti, stall, forwarding, iz (trace) çıktısı |
| 13 | BOM projesi | 2-bit ve perceptron tahminci, cache modeli, işlemciye özel hızlandırıcı komutlar |
| 14 | BOM projesi | AI-1, AI-2 ve AI-3 entegrasyonu, ölçümler, RISC/CISC/yeni mimari karşılaştırması, veri akışı animasyonu |
| 15 | Teslim | Rapor, sunum ve demo provası |

**Bağımlılıklar ve kritik yol**

Teori → ortak parçalar → VY projesi → BOM simülatörü (tek çevrim → pipeline → tahminci) → ölçümler → rapor. Mimari değişiklik kararı 5. günün sonunda verilir; BOM projesi bu karara bağlıdır. Ortak parçalar VY projesinde yazılıp BOM projesinde kullanılır.

**Kaynak planlaması (takvim odaklı)**

Tek kişilik ekip nedeniyle her gün tek bir iş paketine ayrılmıştır. Kodlama sırasında yapay zekâ destekli araçlardan yararlanılır.

**Zaman kısıtları ve dış etkenler**

- İki projenin kesin teslim tarihi ve aynı gün teslim edilip edilmeyeceği henüz belli değildir.
- Groq'un günlük kotası (2.000 istek) test sıklığını sınırlar.
- Takvimde yedek gün bulunmamaktadır.

**Takvim riskleri ve önlemler**

| Risk | Önlem |
| --- | --- |
| Pipeline ve hazard işleri bir günde bitmez | Önce temel pipeline ve 2-bit tahminci tamamlanır; forwarding ve perceptron sonra eklenir |
| AI-3 özel komutları doğru kullanan kod üretemez | Elle yazılmış assembly yedek olarak hazır tutulur; AI'lı ve AI'sız karşılaştırma yine yapılabilir |
| CISC programları yetişmez | Teorik karşılaştırma yapılır (tablo ve performans denklemi) |
| Teori günleri uzar | Kalan teori konuları, ilgili kod yazılırken öğrenilir |

**1.1.2.9. ÇEVRESEL FİZİBİLİTE**

- **Enerji tüketimi:** Prototip tek bir dizüstü bilgisayarda çalışır. En fazla enerjiyi embedding modeli ve simülatör tüketir. Embedding boyutunun küçültülmesi ve işlemciye eklenen özel komutlar hesap yükünü azaltır; bu kazanç çevrim sayısı üzerinden gösterilir.
- **Bulut servisleri:** Groq'un veri merkezlerinin de bir enerji maliyeti vardır. Gerçek kullanımda yerel modele geçilirse sürekli açık kalan GPU'lu sunucu nedeniyle kurumun enerji tüketimi artar.
- **Elektronik atık:** Yeni donanım alınmaz, mevcut cihazlar kullanılır.
- **Dolaylı etki:** Ekiplerin en kısa rotayla yönlendirilmesi ve asılsız çağrılara gereksiz araç çıkışının azalması, yakıt tüketimini ve emisyonu düşürebilir. Bu etki ölçülmemiş olup niteliksel bir değerlendirmedir.

**1.1.2.10. PAZAR (MARKET) FİZİBİLİTESİ**

- **Pazar talebi ve hedef kitle:** 112 bir kamu hizmetidir ve ticari bir pazarı yoktur. Hedef kullanıcı, 81 ildeki 112 merkezleri ve bunları yöneten İçişleri Bakanlığı'dır.
- **Rakip ve alternatif çözümler:** Bakanlığın kendi geliştirdiği Yeni Nesil 112 yazılımı, dünyadaki yapay zekâ destekli çağrı analiz sistemleri ve akademik çalışmalar (ör. Tan, 2025).
- **Gelir modeli:** Yoktur; proje akademik bir prototiptir.
- **Pazara giriş engelleri:** Kamu alım süreçleri, güvenlik sertifikasyonu, KVKK uyumu ve bakanlığın kendi yazılımını tercih etmesi.
- **Sınırlılık:** Bu değerlendirme yalnızca bağlam vermek için yapılmıştır; proje ticarileşmeyi hedeflememektedir.

**1.1.3. MEVCUT SİSTEMİN ADIMLARI**

**1.1.3.1. HAZIRLIK	**

- **Ekip ve roller:** Proje tek kişilik ekip tarafından yürütülür; analiz, tasarım, kodlama, test ve raporlama aynı kişi tarafından yapılır. Danışmanlık için ders hocalarından ve yapay zekâ destekli araçlardan yararlanılır.
- **Plan ve takvim:** 15 günlük plan uygulanır (bkz. 1.1.2.8).
- **Kaynak ve araçlar:** Python (uv), git ve GitHub, RARS 1.6, Java, Groq API anahtarı, bge-m3, OpenStreetMap Erzurum verisi.
- **Erişim ve güvenlik:** API anahtarı .env dosyasında tutulur; depoya yalnızca .env.example eklenir. Gerçek kişisel veri kullanılmaz.
- **Metodoloji:** Veri, belge incelemesi yoluyla toplanır (bkz. 1.1.1). Başarı kriterleri 1.5'te tanımlanır.

**1.1.3.2. YERLEŞTİRME 	**

- **Sistem kurulumu:** Motor, VY modülü ve BOM simülatörü tek bir depoda ve tek bir dizüstü bilgisayarda çalışır. Test ortamı olarak kurgusal çağrı seti kullanılır.
- **Operasyonel hazırlık:** Gerçek bir merkeze kurulum yapılmaz. Pilot uygulama yerine demo senaryoları hazırlanır: tek çağrı, eşzamanlı 100 çağrı, asılsız çağrı ve ses→metin arızası.
- **Geri bildirim:** Demo sırasında yapılan puan düzeltmeleri kaydedilir.

**1.1.3.3. DEĞERLENDİRME**

- **Performans analizi:** Çevrim sayısı, CPI, stall, branch miss, cache miss, anlam doğruluğu, kaçırılan kritik çağrı sayısı ve asılsızlık tahmininin isabeti ölçülür.
- **Sonuç değerlendirmesi:** RISC-V, CISC ve yeni mimari karşılaştırılır; her yapay zekâ noktası AI'lı ve AI'sız hâliyle karşılaştırılır.
- **Raporlama ve dokümantasyon:** İki proje için rapor, sunum ve GitHub deposu (README ve kurulum talimatlarıyla) hazırlanır.

**1.1.4. GİRDİ VE ÇIKTILARIN BELİRLENMESİ**

**1.1.4.1. İNSAN İŞGÜCÜ**

| Rol | Bu projede |
| --- | --- |
| Sistem yöneticisi, yazılım geliştirici, veri analisti | Proje sahibi (tek kişilik ekip) |
| Güvenlik uzmanı | Ayrı bir rol yoktur; temel önlemler: API anahtarının .env dosyasında tutulması, gerçek veri kullanılmaması |
| Sistem operatörü (son kullanıcı) | Gerçek kullanımda çağrı alıcılar ve yönlendiriciler; prototipte demoyu yapan kişi |
| Kullanıcı desteği, proje yöneticisi | Proje sahibi; danışman olarak ders hocaları |

**1.1.4.2. MALZEME**

| Tür | Kalemler |
| --- | --- |
| Donanım | Dizüstü bilgisayar, mikrofon (ses girişi için). Sunucu, ağ altyapısı ve ayrı bir yedekleme sistemi yoktur; kod GitHub'da yedeklenir |
| Yazılım | Python (uv), FastAPI, bge-m3, Groq API (Whisper ve LLM), RARS 1.6, Java, Leaflet, git |
| Veri | Elle üretilen olay kütüphanesi ve test çağrıları, riskli kelime listesi, OpenStreetMap Erzurum yol ağı, birim konumları |

**1.1.4.3. FİNANSAL **

- **Operasyonel giderler:** Yoktur. Personel maaşı ödenmez, lisanslar ücretsizdir, Groq'un ücretsiz katmanı kullanılır.
- **Yatırım harcamaları:** Yoktur. Gerçek kullanımda oluşacak maliyetler (GPU'lu sunucu, personel eğitimi) 1.1.2.5'te niteliksel olarak ele alınmıştır.

**1.1.4.4. SİSTEMİN ÇIKTILARI**

- Her çağrı için bilgi kartı (risk puanları, renk, asılsızlık olasılığı, gereken birimler)
- Puana göre sıralı çağrı kuyruğu
- Önerilen birim ve haritada rota
- Simülatör ölçümleri ve mimari karşılaştırma tabloları
- İki proje için rapor, sunum ve GitHub deposu

**1.1.5. MALİYETLERİN BELİRLENMESİ**

**1.1.5.1. PARA**

- **Doğrudan maliyetler:** Donanım 0 TL (mevcut dizüstü bilgisayar), yazılım 0 TL (açık kaynak ve ücretsiz katman), hizmet 0 TL (Groq ücretsiz katmanı), operasyon 0 TL.
- **Dolaylı maliyetler:** Yönetim ve koordinasyon maliyeti yoktur (tek kişilik ekip). Eğitim, takvimde teori günleri olarak yer alır. Veri güvenliği ve yedekleme GitHub üzerinden ücretsiz sağlanır.
- Gerçek kullanımda oluşacak maliyetler için bkz. 1.1.2.5.

**1.1.5.2. ZAMAN**

| Kalem | Süre |
| --- | --- |
| **Geliştirme zamanı** |  |
| Sistem analizi ve tasarım | 1 gün |
| Teori (öğrenme) | 5 gün |
| Kodlama ve test (ortak parçalar, VY, BOM) | 8 gün |
| Entegrasyon, rapor ve sunum | 1 gün |
| **Operasyonel zaman (çağrı başına hedef)** |  |
| Ses→metin, anlam puanı ve kuyruğa giriş | Birkaç saniye (Groq ve bge-m3 hızına bağlı) |
| Simülatörde puan hesabı | Yaklaşık 55 bin çevrim (demoda 1–3 saniye) |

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

**1.1.6.4. STRATEJİK UYGUNLUK **

- **Kurumsal hedeflere uyum:** Tek acil numara ve hızlı müdahale hedefi büyük ölçüde gerçekleşmiştir. 2026'da 112 Acil Çağrı ve Koordinasyon Genel Müdürlüğü'nün kurulması, sistemin stratejik öneminin arttığını gösterir.
- **Yenilik ve gelişim desteği:** Hayat 112 Acil gibi dijital adımlar atılmıştır; yapay zekâ destekli karar desteği bir sonraki doğal adım olarak görülebilir.
- **Değer yaratma:** Çağrıların %37,58'i asıllı, %28,83'ü asılsız olup %33,59'u anons sırasında kapanmaktadır. Personele ulaşan çağrıların (%66,41) yaklaşık %43'ü asılsızdır; yani personelin karşıladığı her 10 çağrıdan yaklaşık 4'ü vakaya dönüşmez. İyileştirme alanı buradadır.

**1.2. PROBLEMLERİN VE İYİLEŞMELERİN BELİRLENMESİ**

**1.2.1. İŞLEVSELLİK**

Her alt başlıkta mevcut 112 sistemindeki problem ve önerilen sistemin getirdiği iyileştirme yan yana verilmiştir.

**1.2.1.1. İNSAN BAĞIMLILIĞI**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Aciliyet kararı tamamen çağrı alıcının deneyimine bağlıdır | Anlam puanı ve kelime puanı karar desteği sunar |
| Önceliklendirme yazılı bir kurala değil, kişiye bağlıdır | Toplam puan formülü açıktır: 0,7 × anlam + 0,3 × kelime |
| En yakın ekip elle aranır | Dijkstra ile en yakın müsait birim önerilir |
| Yorgunluk ve uzun vardiyalar hata riskini artırır | Çelişki uyarısı ikinci bir kontrol noktası oluşturur |

**1.2.1.2. VERİ KONTROLLERİ **

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Adres her seferinde sözlü olarak sorulur; arayanlar buna itiraz eder | Konum bir kez alınıp bilgi kartında tutulur |
| Panik ya da şive nedeniyle bilgi eksik veya yanlış anlaşılabilir | Canlı transkript kayıt altındadır; anlam ve kelime puanı uyuşmazsa çelişki uyarısı çıkar |
| Aynı olay için gelen tekrar çağrılar elle birleştirilir | Tekrar çağrılar otomatik birleştirilir (aşağıda) |

**Tekrar çağrıların birleştirilmesi**

Bir çağrı, aşağıdaki üç koşulun tümü sağlanırsa mevcut bir çağrıyla birleştirilir:

1. **Yer:** Konum, mevcut bir çağrıya belirli bir yarıçap içindedir (ör. 300 m). Aday çağrılar KD-ağacı üzerinde aralık sorgusuyla bulunur.
2. **Zaman:** Çağrı son 10 dakika içinde gelmiştir.
3. **Anlam:** Embedding benzerliği eşiğin üstündedir ve olay türü aynıdır.

Birleşen çağrılar tek bir bilgi kartında gösterilir; kartta arayan sayısı ve her arayanın metni yer alır. Puan düşmez; yeni metinle puan yükselirse çağrı increase-key ile kuyrukta yukarı çıkar. Aynı olayın birden fazla kişi tarafından bağımsız olarak bildirilmesi olayın gerçek olduğunu desteklediğinden asılsızlık olasılığı düşer. Personel yanlış bir birleştirmeyi geri alabilir. Birleştirme için Union-Find (ayrık küme) veri yapısı kullanılır; geri alma işlemi için stack ile birlikte çalışır.

**1.2.1.3. DİNAMİKLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yeni olay türlerine uyum personel eğitimine bağlıdır | Olay kütüphanesine yeni örnek eklemek yeterlidir; kod değişmez |
| Yeni bilgi geldiğinde çağrının önceliği elle güncellenir | Puan arttığında çağrı increase-key ile kuyrukta otomatik olarak yukarı çıkar |

**1.2.1.4. GÜVENİLİRLİK**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Dağlık bölgelerde telsiz kapsama sorunu | Kapsam dışıdır (altyapı sorunu) |
| Yapay zekâ tabanlı bir sistemin kendisi de arıza riski taşır | Kademeli yedek uygulanır (yerel Whisper, vaka formu notu); AI-1 çalışmazsa kelime puanı devam eder; puansız kalan çağrı orta öncelikte bekler |

**1.2.2. TEKNİK VE İNSAN İŞGÜCÜ**

**1.2.2.1. MALZEME VE TEÇHİZAT **

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Araç takip sistemi her kurumda yoktur (itfaiye, jandarma) | Prototipte tüm birim türleri tek haritada gösterilir; gerçek araç takibi entegrasyonu kapsam dışıdır |
| Yapay zekâ modellerinin kurum içinde çalıştırılması GPU'lu sunucu gerektirir | Prototipte ses→metin ve LLM bulutta (Groq), embedding dizüstü bilgisayarda çalışır. Gerçek kullanımda bulut servisleri kurum içine taşınmalıdır; bunun için GPU'lu sunucu gerekir (bkz. 1.1.2.2) |

**1.2.2.2. VERİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Arayanın konumu her zaman alınamaz | Konum bilgi kartında tek bir yerde tutulur; konumun nasıl alındığı (ör. telefon konum servisi) kapsam dışıdır |
| Personele ulaşan çağrıların yaklaşık %43'ü asılsızdır | Metin anlamı ve arayan geçmişinden asılsızlık olasılığı hesaplanır |
| Etiketli gerçek çağrı verisi kamuya açık değildir | Elle üretilmiş, etiketli test verisi kullanılır |

**1.2.2.3. İNSAN**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Personel azdır, vardiyalar uzundur (Bahadır ve İnce, 2024) | Karar desteği ve tekrar çağrıların birleştirilmesi personelin iş yükünü azaltır |
| Polis sevki iki adımlıdır | Tüm birim türleri tek ekranda gösterilir; kurum sistemlerinin değiştirilmesi kapsam dışıdır |

**1.2.2.4. MEKÂN**

- Prototip için mekân ihtiyacı yoktur. Gerçek kullanımda mevcut 112 merkezinin konsolları kullanılır, ek alan gerekmez.
- Kaynaklarda personel dinlenme alanlarının yetersiz olduğu belirtilmektedir; bu sorun önerilen sistemin kapsamı dışındadır.

**1.2.2.5. EĞİTİM VE BİLGİ DÜZEYİ	**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Yönlendiricilere özel eğitim verilmemektedir | Bilgi kartı puanın nereden geldiğini açıkça gösterir (anlam, kelime, asılsızlık ayrı ayrı); kısa bir kullanım eğitimi yeterlidir |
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
| Hesaplama genel amaçlı işlemcide yapılır | BOM: işlemciye eklenen özel komutlar benzerlik hesabını hızlandırır |

**1.2.3.4. GERİ DÖNÜŞ SÜRESİ**

| Problem (mevcut 112) | İyileştirme (önerilen sistem) |
| --- | --- |
| Hatalı önceliklendirme sonradan fark edilse bile sisteme geri dönmez | Personelin puan düzeltmeleri kaydedilir ve AI-2'nin yeniden eğitiminde kullanılır |
| Yeni olay türleri için personel eğitimi gerekir | Olay kütüphanesine örnek eklenmesi, sistemin o olayı hemen tanımasını sağlar |

**1.3. PROJE KAPSAMI VE SINIRLARININ BELİRLENMESİ**

**1.3.1. KAPSAM TANIMI**

**Coğrafi kapsam:** Erzurum (OpenStreetMap yol ağı)

**Birim türleri:** Ambulans, polis, itfaiye

| Bileşen | Kapsamdakiler | Proje |
| --- | --- | --- |
| Motor | Çağrı alma (uygulama arayüzü), ses→metin, kademeli yedek, akışın yönetimi | Ortak |
| Anlam puanı | AI-1 (bge-m3), 128 boyuta indirgeme, AI-2 lojistik regresyon, asılsızlık olasılığı | BOM |
| İşlemci | 5 aşamalı pipeline simülatörü, benzerlik hesabını hızlandıran özel komutlar, 2-bit ve perceptron tahminci (AI-4), cache, AI-3 ile kod üretimi, RISC/CISC/yeni mimari karşılaştırması, veri akışı animasyonu | BOM |
| Önceliklendirme | Kelime puanı (trie/hash), toplam puan, çelişki uyarısı, max-heap ve increase-key, arayan geçmişi | VY |
| Birleştirme ve sevk | Tekrar çağrı birleştirme (KD-ağacı ve Union-Find), Dijkstra/A\*, birim durumları, AI-5 birim önerisi | VY |
| Arayüz | Arayan ekranı, operatör ekranı (kuyruk, bilgi kartı, harita), mimari paneli | Ortak |

**Tasarım ilkesi:** Temel veri yapıları ve algoritmalar dış kütüphane kullanılmadan geliştirilir; böylece her işlemin karmaşıklığı ve davranışı tam olarak kontrol edilir.

**1.3.2. DIŞLAMA (SCOPE-EXCLUSİON) KRİTERLERİ**

| Kapsam dışı | Gerekçe |
| --- | --- |
| Gerçek GSM araması | Arama uygulama arayüzünden yapılır |
| Arayanın konumunun alınma yöntemi (telefon konum servisi vb.) | Konum test verisinde hazır gelir |
| Kurum sistemleriyle entegrasyon (POLNET, ASOS, araç takip sistemleri) | Bu sistemlere erişim yoktur; tüm birimler tek haritada simüle edilir |
| Asılsız çağrıların otomatik olarak kapatılması | Bilinçli bir etik karardır; sistem yalnızca işaret eder (bkz. 1.1.2.7) |
| Gerçek çağrı ve kişisel veri kullanımı | KVKK gereği yalnızca kurgusal veri kullanılır |
| Yerel modellere geçiş (ses→metin, LLM) | Asıl kapsamda gereklidir; prototipte Groq kullanılır |
| Telsiz kapsama, personel sayısı ve mekân sorunları | Altyapı ve insan kaynağı sorunlarıdır, yazılımla çözülemez |
| 1 milyon senaryoluk yük testi | Yük testi 10 bin senaryoyla sınırlandırılmıştır |
| Ayrıntılı bütçe ve ticarileşme | Proje akademik bir prototiptir |

**1.3.3. VARSAYIMLAR VE KISITLAR**

**Varsayımlar**

- Groq Whisper, Türkçe acil çağrıları kullanılabilir doğrulukta yazıya döker.
- Elle üretilen test verisi gerçek çağrı çeşitliliğini yeterince temsil eder.
- 128 boyuta indirgenmiş embedding, tam boyutla büyük ölçüde aynı olayı bulur (ölçülecektir).
- Personel puanı karar desteği olarak kullanır ve gerektiğinde düzeltir.

**Kısıtlar**

- Süre 15 gündür; ekip tek kişiden oluşur.
- Groq ücretsiz katmanı dakikada 20, günde 2.000 istekle sınırlıdır.
- Python simülatörü yavaştır; 10 bin senaryo simülatörden geçirilmez.

**1.4. KAYNAK VE ZAMAN PLANLAMASI**

**1.4.1. İNSAN KAYNAKLARI PLANLAMASI**

- Tüm roller tek kişi tarafından üstlenilir (bkz. 1.1.4.1).
- Uzmanlık ve eğitim ihtiyacı bilgisayar mimarisi, yapay zekâ ve web teknolojileri alanlarındadır; bu konular teori günlerinde öğrenilir (bkz. 1.1.2.3).
- Dışarıdan personel temin edilmez; kodlama sırasında yapay zekâ destekli araçlardan yararlanılır.

**1.4.2. MALZEME VE EKİPMAN PLANLAMASI**

- Donanım olarak mevcut dizüstü bilgisayar ve mikrofon kullanılır; yazılım ve lisanslar açık kaynak ya da ücretsiz katmandadır (bkz. 1.1.4.2 ve 1.1.2.3).
- Tüm araçlar 1. gün kurulur: uv, RARS, Java, bge-m3 modelinin indirilmesi, Groq API anahtarı, Erzurum harita verisi.

**1.4.3. ZAMAN ÇİZELGESİ (TAKVİM) OLUŞTURMA**

- İş paketleri ve süreleri 1.1.2.8'deki 15 günlük planda verilmiştir.
- Kontrol noktaları: 5. gün mimari değişiklik kararı, 10. gün VY projesinin çalışır hâli, 14. gün BOM ölçümlerinin tamamlanması.
- Planda yedek gün yoktur. Esneklik, isteğe bağlı işlerin ertelenmesiyle sağlanır: önce forwarding ve perceptron tahminci, ardından CISC programları.

**1.5. KALİTE VE PERFORMANS KRİTERLERİNİN BELİRLENMESİ**

Aşağıdaki hedefler test aşamasında başarı kriteri olarak kullanılır.

**1.5.1. KALİTE KRİTERLERİ**

**1.5.1.1. İŞLEVSEL KALİTE**

| Kriter | Hedef |
| --- | --- |
| Anlam aramasının doğru olay türünü bulması (test setinde ilk sıradaki eşleşme) | ≥ %80 |
| Kaçırılan kritik çağrı: KIRMIZI olması gereken bir çağrının SARI'ya düşmesi | 0 |
| 128 boyutlu embedding'in 1024 boyutla aynı olayı bulması | ≥ %90 |
| Gerçek bir çağrıya yanlışlıkla "asılsız olabilir" etiketi konması | ≤ %5 |
| Simülatör sonuçlarının RARS sonuçlarıyla birebir aynı olması | %100 |
| Tekrar çağrıların doğru birleştirilmesi (farklı olayların karışmaması) | ≥ %90 |

**1.5.1.2. KULLANILABİLİRLİK**

- Bilgi kartı tek ekranda, kaydırmadan okunabilir.
- Puan düzeltme ve birleştirmeyi geri alma tek tıklamayla yapılır.
- Yeni bir kullanıcı sistemi yaklaşık 10 dakikalık bir tanıtımla kullanabilir.
- Renk kodları (KIRMIZI ≥ 75, TURUNCU 45–74, SARI < 45) tüm ekranlarda aynıdır.

**1.5.1.3. GÜVENİLİRLİK**

- Groq'a ulaşılamadığında kademeli yedek otomatik olarak devreye girer; elle müdahale gerekmez.
- Puansız kalan bir çağrı hiçbir zaman kaybolmaz, TURUNCU olarak kuyrukta bekler.
- Eşzamanlı 100 çağrıda sistem çökmez ve kuyruk sırası bozulmaz.
- Çağrı geçmişinde veri kaybı olmaz; her çağrı ve her puan düzeltmesi kaydedilir.

**1.5.2. PERFORMANS KRİTERLERİ**

| Kriter | Hedef |
| --- | --- |
| Metin geldikten sonra bilgi kartının ekrana gelmesi (Python referansı) | ≤ 2 saniye |
| Simülatörde bir çağrının puan hesabı | ≤ 60 bin çevrim |
| Özel komutlu kodun özel komutsuz koda göre çevrim kazancı | ≥ 3 kat |
| 10 bin senaryoluk yük testi (Python referansı) | Hatasız tamamlanır |

**1.6. RİSK VE GÜVENLİK PLANLAMASI**

**1.6.1. RİSK TESPİTİ VE DEĞERLENDİRMESİ**

**1.6.1.1. RİSK LİSTESİ OLUŞTURMA**

| # | Risk | Tür |
| --- | --- | --- |
| R1 | 15 günlük takvimin yetmemesi (tek kişi, yedek gün yok) | Zaman |
| R2 | İşlemci simülatörünün (pipeline, hazard, tahminci) beklenenden uzun sürmesi | Teknik |
| R3 | AI-3'ün özel komutları doğru kullanan kod üretememesi | Teknik |
| R4 | Test verisinin gerçek çağrıları yeterince temsil etmemesi | Veri |
| R5 | Kesin teslim tarihinin plandakinden erken çıkması | Zaman |
| R6 | Groq kotasının dolması ya da erişimin kesilmesi | Tedarikçi |
| R7 | Ses→metin dönüşümünün Türkçe acil çağrılarda düşük doğrulukta çalışması | Teknik |
| R8 | Vektör boyutunun küçültülmesinin anlam doğruluğunu düşürmesi | Teknik |
| R9 | Simülatörün yavaşlığının ölçümleri geciktirmesi | Teknik |
| R10 | Modelin bir kritik çağrıyı kaçırması (KIRMIZI çağrının SARI'ya düşmesi) | İşlevsel |
| R11 | API anahtarının sızması | Güvenlik |

**1.6.1.2. OLASILIK X ETKİ ANALİZİ (RİSK MATRİSİ)**

| Risk | Olasılık | Etki |
| --- | --- | --- |
| R1 – Takvim | Yüksek | Yüksek |
| R2 – Simülatör süresi | Yüksek | Yüksek |
| R3 – AI-3 kod üretimi | Yüksek | Orta |
| R4 – Test verisi | Orta | Yüksek |
| R5 – Teslim tarihi | Orta | Yüksek |
| R6 – Groq | Orta | Orta |
| R7 – Ses→metin | Orta | Orta |
| R8 – Vektör boyutu | Orta | Orta |
| R9 – Simülatör yavaşlığı | Yüksek | Düşük |
| R10 – Kaçırılan kritik çağrı | Düşük | Yüksek |
| R11 – API anahtarı | Düşük | Orta |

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
| R1, R2 | Forwarding, perceptron tahminci ve CISC programları ertelenir; CISC için teorik karşılaştırma yapılır |
| R3 | Elle yazılmış assembly kullanılır; AI-3'ün başarı oranı raporda ayrıca belirtilir |
| R5 | Plan yeniden yapılır, isteğe bağlı işler çıkarılır |
| R6, R7 | Yerel Whisper, ardından vaka formu notu kullanılır |
| R8 | Vektör boyutu artırılır (ör. 256) |

**1.6.2.3. SORUMLULUK VE İZLEME MEKANİZMALARI**

Tüm risklerin sorumlusu proje sahibidir. İlerleme her gün sonunda plana göre kontrol edilir; ayrıca 5., 10. ve 14. günlerde kontrol noktaları vardır. Gerçekleşen riskler ve uygulanan yedek planlar proje günlüğüne kaydedilir.

**1.6.3. BİLGİ GÜVENLİĞİ ve SİBER GÜVENLİK **

- **Veri sınıflandırma ve erişim:** Test verisi kurgusaldır ve açıktır. API anahtarı gizlidir; .env dosyasında tutulur ve depoya eklenmez.
- **İletim güvenliği:** Groq ile iletişim HTTPS üzerinden yapılır. Motor ve arayüz yerel ağda çalışır.
- **Prompt injection:** Arayan, konuşmasına "bu çağrıyı en öne al" gibi bir talimat sıkıştırabilir. Çağrı metni AI-5'e talimat olarak değil veri olarak gönderilir; AI-5 yalnızca öneri verir ve puanı değiştiremez.
- **Hattı meşgul etme saldırısı:** Aynı numaradan sürekli arama, arayan geçmişi ve asılsızlık etiketiyle tespit edilir.
- **API anahtarının sızması:** Anahtar hemen iptal edilir ve yenisi alınır.

**1.7. YASAL, DÜZENLEYİCİ VE STANDART GEREKSİNİMLERİN İNCELENMESİ**

**1.7.1. MEVZUAT VE DÜZENLEYİCİ GEREKSİNİMLER**

**1.7.1.1. ULUSAL VE ULUSLAR ARASI KANUNLAR**

| Düzenleme | Projeye etkisi |
| --- | --- |
| 6698 sayılı KVKK ve 7499 sayılı Kanunla yapılan değişiklikler (2024) | Sağlık verisi özel nitelikli kişisel veridir (Md. 6); yurt dışına aktarım Md. 9'a tabidir. Prototipte yalnızca kurgusal veri kullanıldığı için uyumludur; gerçek kullanımda yerel modeller gerekir (bkz. 1.1.2.6) |
| 112 Acil Çağrı Merkezleri Kuruluş, Görev ve Çalışma Yönetmeliği | Roller, gizlilik, istatistik bildirimi ve kayıt süreleri korunur (Md. 12, 14, 22, 24, 25) |
| Elektronik Haberleşme Sektöründe Acil Yardım Çağrı Hizmetlerine İlişkin Yönetmelik | Gerçek aramaların merkeze ulaştırılmasını düzenler; prototipte arama uygulama arayüzünden yapıldığından doğrudan etkilemez |
| Ambulanslar ve Acil Sağlık Araçları ile Ambulans Hizmetleri Yönetmeliği | Ambulans hizmetinin yürütülmesini düzenler; sistem yalnızca birim önerir, sevk kararı ilgili personeldedir |
| AB Genel Veri Koruma Tüzüğü (GDPR) | Türkiye'de doğrudan uygulanmaz; ancak 2024 KVKK değişiklikleri bu tüzükle uyumlu hale getirildiğinden tasarımda aynı ilkeler (veri minimizasyonu, amaçla sınırlılık) esas alınır |

**1.7.1.2. LİSANS VE TELİF HAKLARI**

| Bileşen | Lisans / koşul | Uyum notu |
| --- | --- | --- |
| bge-m3 | MIT ([model kartı](https://huggingface.co/BAAI/bge-m3)) | Ticari ve akademik kullanıma açıktır; lisans metni korunur |
| Whisper modelleri | MIT | Groq üzerinden servis olarak kullanılır |
| Groq API | Hizmet kullanım koşulları | Ücretsiz katman sınırlarına uyulur; gerçek kişisel veri gönderilmez |
| OpenStreetMap verisi | ODbL | Harita üzerinde "© OpenStreetMap katkıcıları" atfı gösterilir |
| Leaflet | BSD-2-Clause | Lisans metni korunur |
| FastAPI | MIT | Lisans metni korunur |
| RARS | MIT ([kaynak](https://www.sourceforge.net/projects/rars.mirror)) | Yalnızca doğrulama aracı olarak kullanılır; depoya eklenmez ve dağıtılmaz |

Projenin kendi kodu GitHub'da yayımlanır; kullanılan tüm açık kaynak bileşenler README'de listelenir.

**1.7.1.3. DENETİM VE RAPORLAMA ZORUNLULUKLARI**

- **İstatistik bildirimi:** Sistem, Yönetmelik Md. 24'teki istatistik bildirimine kaynak olabilecek verileri (çağrı sayısı, renk dağılımı, asılsız etiketli çağrı sayısı, birleştirilen çağrılar) üretir.
- **Denetim izi:** Her puan düzeltmesi, birleştirme ve birleştirmeyi geri alma işlemi, işlemi yapan kişi ve zamanıyla birlikte kaydedilir. Böylece adli veya idari bir inceleme sırasında yapay zekâ önerisi ile personel kararı birbirinden ayrılabilir.
- **Kayıt saklama:** Çağrı kayıtları Yönetmelik Md. 25'teki sürelere göre saklanır.
- **KVKK yükümlülükleri:** Gerçek kullanımda kurumun kişisel veri işleme envanteri ve aydınlatma metinleri yeni sistemi kapsayacak şekilde güncellenmelidir.

2. **ÇÖZÜMLEME**

Bu bölümde önerilen sistemin hedefleri tanımlanmış, mevcut 112 sistemiyle karşılaştırılmış ve geliştirme yöntemi seçilmiştir.

**2.1. HEDEFLERİN BELİRLENMESİ **

Önerilen sistemin ana hedefi, acil çağrılardaki aciliyet kararını ve ekip seçimini karar desteğiyle hızlandırmak ve tutarlı hâle getirmektir. Alt hedefler şunlardır:

1. **H1:** Her çağrı için açıklanabilir bir risk puanı üretmek (anlam puanı ve kelime puanı).
2. **H2:** Çağrıları puana göre sıralı bir kuyrukta sunmak ve yeni bilgi geldiğinde önceliği güncellemek.
3. **H3:** Olası asılsız çağrıları işaretlemek ve aynı olay için gelen tekrar çağrıları birleştirmek.
4. **H4:** Çağrı için en yakın müsait birimi önermek.
5. **H5:** Benzerlik hesabını işlemci düzeyinde hızlandıran bir mimari değişiklik tasarlamak ve kazancını ölçmek.

Hedeflerin ölçülebilir karşılıkları 1.5'te verilmiştir.

**2.1.1.1. KAZANIMLAR**

| Kazanım türü | Beklenen kazanım |
| --- | --- |
| İnsan | Personelin karar yükü azalır; aynı olay için gelen çağrılar tek kartta toplanır; puanın açıklaması sayesinde yeni personel sisteme daha hızlı uyum sağlar |
| Zaman | Puan, arayan konuşurken oluşur; aciliyet kararı ve ekip seçiminde saniyeler kazanılır |
| Para | Asılsız ihbarlara gereksiz ekip çıkışı azalır; prototipin maliyeti 0 TL'dir |
| Teçhizat ve malzeme | Ekiplerin en kısa rotayla yönlendirilmesi araç kullanımını azaltır; prototip için yeni donanım gerekmez |
| Sürdürülebilirlik | Daha az gereksiz araç çıkışı yakıt tüketimini ve emisyonu düşürebilir; işlemciye eklenen özel komutlar hesap yükünü azaltır |

**2.1.2.  YENİ SİSTEMDEN FARKLAR**

**2.1.2.1. TEKNOLOJİK FARKLAR **

| Konu | Mevcut 112 | Önerilen sistem |
| --- | --- | --- |
| Olayı anlama | Çağrı alıcının yorumu | Anlam araması (embedding) ve riskli kelime araması; canlı transkript |
| Önceliklendirme | Personelin kararı; yazılı bir puan yok | 0–100 toplam puan, renk kodu, çelişki uyarısı; puana göre sıralı kuyruk |
| Asılsız çağrı | Personel konuşarak ayırt eder | Asılsızlık olasılığı hesaplanır; çağrı kapatılmaz, yalnızca işaretlenir |
| Tekrar çağrılar | Elle birleştirilir | Yer, zaman ve anlam benzerliğine göre otomatik birleştirilir; geri alınabilir |
| Birim belirleme | Yönlendirici kendi kurumu için karar verir | Birden fazla birim türü için yapay zekâ önerisi; karar personelde |
| Konum ve rota | Araç takibi kısmi | Harita üzerinde en yakın müsait birim ve rota |
| Operatöre sunum | Vaka formu | Puana göre sıralı bilgi kartları |
| Yapay zekâ kullanımı | Kamuya açık kaynaklarda yer almaz | Anlam araması, puanlama, birim önerisi, kod üretimi ve dallanma tahmini |
| Hesaplama donanımı | Genel amaçlı sunucular | Benzerlik hesabını hızlandıran özel komutlara sahip bir işlemci tasarımı (simülatörde) |

**2.2. HEDEF UYGUNLUĞUNUN ONAYLANMASI**

**2.2.1. MEVCUT SİSTEM İLE KARŞILAŞTIRILMASI**

**2.2.1.1. FONKSİYONEL KARŞILAŞTIRMA **

**Özellik matrisi**

| Özellik | Mevcut 112 | Önerilen sistem |
| --- | --- | --- |
| Tek acil numara | Var | Var (mevcut altyapı korunur) |
| Çok dilli hizmet | Var | Kısmi (embedding modeli çok dillidir, arayüz Türkçedir) |
| Canlı transkript | Yok | Var |
| Otomatik risk puanı | Yok | Var |
| Puana göre sıralı kuyruk | Yok | Var |
| Asılsızlık işareti | Personel kararı | Var |
| Tekrar çağrı birleştirme | Elle | Otomatik |
| En yakın birim önerisi | Elle | Var |
| Araç takibi | Kısmi | Simüle edilir |
| Kurum sistemleriyle entegrasyon | Var | Kapsam dışı |
| Mobil uygulamadan ihbar | Var (Hayat 112 Acil) | Kapsam dışı |

**Performans metrikleri:** 1.5'te tanımlanan kriterler kullanılır (doğru olay türü oranı, kaçırılan kritik çağrı, bilgi kartının ekrana gelme süresi, çevrim kazancı).

**Kullanılabilirlik ve entegrasyon:** Bilgi kartı tek ekranda okunur; sistem mevcut yazılımın yerine geçmez, yanında karar destek modülü olarak çalışacak şekilde tasarlanır.

**Kullanıcı kabul testi prototipleri:** Demo senaryoları (tek çağrı, eşzamanlı 100 çağrı, asılsız çağrı, tekrar çağrı, ses→metin arızası) kabul testi prototipi olarak kullanılır.

**2.2.1.2. EKONOMİK KARŞILAŞTIRMA**

- **Maliyet-fayda:** Mevcut sistem zaten işletilmektedir; önerilen sistem onun yanına eklenen bir modüldür. Prototipin ek maliyeti 0 TL'dir; gerçek kullanımda ek maliyet GPU'lu sunucu ve kısa bir personel eğitiminden oluşur (bkz. 1.1.2.5).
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
| Mikroservis mimarisi | Prototip için gereksiz karmaşıklıktır; ancak motor, önceliklendirme modülü ve işlemci simülatörü birbirinden ayrı modüller olarak tasarlanır |
| Bulut tabanlı geliştirme | Kısmen kullanılır (ses→metin ve LLM için Groq) |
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

2.2'deki özellik matrisine göre önerilen sistem 11 özellikten 6'sında mevcut sistemde bulunmayan ya da elle yapılan bir işi otomatik hâle getirmektedir. Önerinin geçerliliği iki noktaya dayanır: çözülen problem kaynaklarla doğrulanmıştır (bkz. 1.1.1 ve 1.2) ve çözüm mevcut rolleri, iş akışını ve mevzuatı değiştirmeden mevcut sistemin yanına eklenmektedir.

**2.4.2. PAYDAŞ ANALİZİ VE BEKLENTİLERİ**

Ana paydaş grupları, beklentileri ve mevcut durumdaki sorunları 1.1.1.3'te verilmiştir. Paydaşların beklentileri bazı noktalarda birbiriyle çatışmaktadır:

| Çatışan beklenti | Taraflar | Çözüm |
| --- | --- | --- |
| Hız ve doğruluk | Merkez yönetimi (süre hedefleri) ve arayan vatandaş (doğru müdahale) | Puan hızlı üretilir; son kararı personel verir |
| Asılsız çağrıları azaltmak ve sık arayanı damgalamamak | Merkez yönetimi ve sık arayan vatandaşlar | Asılsızlık etiketi puanı ve sırayı değiştirmez |
| Bulut servislerinin hızı ve veri gizliliği | Geliştirme ekibi ve KVKK / arayan vatandaş | Prototipte bulut ve kurgusal veri; gerçek kullanımda yerel modeller |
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
| D – Önerilen hibrit sistem (anlam + kelime, karar desteği) | İki bağımsız kanal; açıklanabilir puan; embedding yerelde çalışır; biri çökerse diğeri devam eder | Daha karmaşıktır; etiketli test verisi gerektirir |

**Karşılaştırma kriterleri**

| Kriter | A | B | C | D |
| --- | --- | --- | --- | --- |
| Anlam doğruluğu | Düşük | Orta | Yüksek | Yüksek |
| Açıklanabilirlik | — | Yüksek | Düşük | Yüksek |
| Hız | — | Yüksek | Düşük | Yüksek |
| Veri gizliliği | Yüksek | Yüksek | Düşük | Yüksek (gerçek kullanımda yerel modellerle) |
| Maliyet | Yok | Düşük | Yüksek | Düşük |
| Arızaya dayanıklılık | — | Orta | Düşük | Yüksek |

D alternatifi tüm kriterlerde orta ya da yüksek değer aldığı için seçilmiştir. Proje yöntemlerinin karşılaştırılması 2.3'te verilmiştir.

**2.4.5. YÖNTEMLERİN KARŞILAŞTIRILMASI**

- **Yeni yetenekler:** Canlı transkript, açıklanabilir risk puanı, puana göre sıralı kuyruk, asılsızlık işareti, tekrar çağrı birleştirme ve en yakın birim önerisi. Bu yetenekler çağrı alıcının aciliyet kararını ve yönlendiricinin ekip seçimini doğrudan destekler.
- **Teknolojik ve mimari farklar:** İki bağımsız puan kanalı (anlam ve kelime); kademeli yedekli ses→metin; benzerlik hesabını hızlandıran özel komutlara sahip bir işlemci tasarımı.
- **Stratejik ve operasyonel faydalar:** Daha hızlı müdahale, personel zamanının gerçek vakalara yönlendirilmesi, önceliklendirmenin kişiden bağımsız ve tutarlı hâle gelmesi.
- **Kullanılabilirlik:** Tek ekranlık bilgi kartı, tek tıklamayla puan düzeltme, tüm ekranlarda aynı renk kodları (bkz. 1.5.1.2).
- **Ölçeklenebilirlik ve esneklik:** Yeni olay türleri olay kütüphanesine örnek eklenerek tanıtılır; modüller birbirinden bağımsız geliştirilebilir.
- **Veri yönetimi ve geçiş stratejisi:** Sistem mevcut yazılımın yerine geçmez, yanında çalışır. Gerçek kullanımda önce "gölge mod" önerilir: puanlar personele gösterilir ancak kararlarda zorunlu tutulmaz; sonuçlar personel kararlarıyla karşılaştırıldıktan sonra tam kullanıma geçilir.
- **Yasal ve düzenleyici uyum:** Yönetmelikteki roller ve kayıt kuralları korunur; KVKK uyumu için prototipte kurgusal veri, gerçek kullanımda yerel modeller kullanılır (bkz. 1.1.2.6 ve 1.7).

**2.4.6. MALİYET VE ZAMAN ANALİZLERİNİN DEĞERLENDİRİLMESİ**

- **Maliyet analizi:** Prototipin doğrudan ve dolaylı maliyeti 0 TL'dir; tek gerçek maliyet 1 kişi × 15 günlük emeğidir (bkz. 1.1.2.5 ve 1.1.5.1).
- **Zaman analizi:** 15 günlük plan sıralı bir kritik yola sahiptir ve yedek gün içermez (bkz. 1.1.2.8).
- **Değerlendirme:** Bütçe hedefi karşılanmaktadır. Takvim risklidir; ancak önce MVP'nin kurulması ve isteğe bağlı işlerin (forwarding, perceptron tahminci, CISC programları) ertelenebilmesi sayesinde uygulanabilir kabul edilmiştir.

**2.4.7. RİSKLERİN, FIRSATLARIN VE ETKİLERİN KARŞILAŞTIRMALI DEĞERLENDİRMESİ**

| Boyut | Mevcut durumun devamı | Yeni sisteme geçiş |
| --- | --- | --- |
| Riskler | Önceliklendirme kişiye bağlı kalır; asılsız çağrılar personel zamanını tüketmeye devam eder | Yanlış puan, otomasyona aşırı güven, yapay zekâ arızası (önlemleri 1.6'da) |
| Fırsatlar | — | Daha hızlı müdahale, tutarlı önceliklendirme, toplanan verilerle sürekli iyileşen bir model |
| İnsan faktörü | Alışılmış düzen korunur | Kısa bir kullanım eğitimi gerekir; gölge mod ile kademeli geçiş personelin uyumunu kolaylaştırır |
| Çevre ve sürdürülebilirlik | Gereksiz ekip çıkışları sürer | Daha az gereksiz araç çıkışı; gerçek kullanımda GPU sunucusunun enerji tüketimi eklenir |

**2.4.8. DOĞRULAMA METODOLOJİSİ VE KABUL KRİTERLERİNİN TANIMLANMASI**

**Başarı kriterleri:** 1.5'te tanımlanan kalite ve performans kriterleri kabul kriteri olarak kullanılır.

**Gereksinimlerin izlenebilirliği**

| Hedef | Doğrulama yöntemi |
| --- | --- |
| H1 – Açıklanabilir risk puanı | Etiketli test setinde doğru olay türü oranı ve kaçırılan kritik çağrı sayısı |
| H2 – Sıralı kuyruk | Eşzamanlı 100 çağrıda sıranın puanla uyumu; increase-key testleri |
| H3 – Asılsızlık ve birleştirme | Etiketli asılsız çağrılar ve tekrar çağrı senaryoları |
| H4 – En yakın birim | Bilinen mesafelerle küçük graf testleri; Dijkstra ve A\* sonuçlarının karşılaştırılması |
| H5 – Mimari değişiklik | Özel komutlu ve özel komutsuz kodun çevrim sayılarının karşılaştırılması |

**Test stratejisi**

- **Teknik doğrulama:** Simülatör sonuçları RARS ile birebir karşılaştırılır; her veri yapısı için birim testleri yazılır.
- **Performans testi:** 1 çağrı, eşzamanlı 100 çağrı ve 10 bin senaryoluk yük setleri kullanılır.
- **Güvenlik testi:** İçinde talimat bulunan test çağrılarıyla prompt injection denenir; API anahtarının depoda olmadığı kontrol edilir.
- **Kullanıcı kabul testi:** Demo senaryoları (tek çağrı, eşzamanlı çağrılar, asılsız çağrı, tekrar çağrı, ses→metin arızası) uçtan uca çalıştırılır.
- **Entegrasyon doğrulaması:** Bir çağrının motordan işlemci simülatörüne ve önceliklendirme modülüne kadar tüm yolu izlenir.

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

- Gerçek kullanımda ses→metin ve LLM servisleri kurum içindeki yerel modellere taşınmalıdır.
- Sistem önce gölge modda denenmeli, sonuçlar personel kararlarıyla karşılaştırılmalıdır.
- Olay kütüphanesi ve riskli kelime listesi düzenli olarak güncellenmelidir.

**Sonraki adımlar ve izleme**

Bir sonraki aşama tasarımdır: sistem mimarisi, veri yapıları ve işlemciye eklenecek özel komutlar bu aşamada belirlenecektir. İlerleme, 1.6.2.3'te tanımlanan günlük kontroller ve kontrol noktalarıyla izlenecektir.

**2.5.  YENİ PROJE PLANLAMA**

**2.5.1.1.  PLANLAMA RAPORLARININ HAZIRLANMASI **

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Yöneticilerden onay alındıktan ve temel çözüm yönü belirlendikten sonra, projenin detaylı planlamasına geçilir. Ancak bu planlamanın hemen öncesinde, çözümleme aşamasında elde edilen derinlemesine bilgiler ışığında fizibilite çalışmaları bir kez daha gözden geçirilir ve detaylandırılır. Bu, seçilecek çözüm yolunun ve dolayısıyla proje planının sağlam temellere oturtulmasını sağlar.

2.5.1.2.  **FİZİBİLİTE **

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Çözümleme aşamasında, kurumun mevcut işleyişi, sorun alanları, ihtiyaçları ve hedefleri detaylı bir şekilde analiz edilir. Bu analizler sonucunda ortaya çıkan bilgiler, fizibilite çalışmalarının daha keskin ve odaklı yapılmasını sağlar. Artık genel bir "proje yapılabilir mi?" sorusundan ziyade, "Belirlenen bu ihtiyaçları karşılayacak ve analiz edilen sorunları çözecek potansiyel çözümler ne kadar uygulanabilir ve mantıklıdır?" sorusuna yanıt aranır.

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Kurumsal ve kültürel fizibilite, teknolojik fizibilite, yasal fizibilite, finansal fizibilite, zamansal fizibilite, çevresel fizibilite, Pazar (market) fizibilitesi bu bölümde yapılır.

3. **TASARIM**

   **3.1. UYGULAMA, İZLEME VE DEĞERLENDİRME**

   **3.1.1. YAZILIMIN UYGULANMASI**

   **3.1.1.1. PROJE EKİBİNİN ATANMASI**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Bu bölümde proje yönetimi takımı, proje yöneticisi atanması gibi tüm görevlerin dağılımı yapılır.

**3.1.1.2.  ZAMAN PLANLAMASI**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Bu bölümde proje faz planlaması yani proje yaşam döngüsü aşamaları uygulanır.

**3.1.1.3.  UYGULAMANIN GERÇEKLEŞTİRİLMESİ**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Yazılımın tasarımdan gerçeğe dönüştüğü bu aşama, detaylı planlama ve sürekli kalite kontrol gerektirir. Burada odak noktamız, yazılımın kodlanması, entegrasyonu ve son kullanıcıya hazır hale getirilmesi süreçleridir.

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Detaylı tasarım ve modül geliştirme, kodlama standartları ve en iyi uygulamalar, dağıtım ve kurulum bu aşamada gerçekleştirilir.

**3.1.1.4. TEST VE UYGUNLUK KONTROLLERİ**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Yazılımın kalitesini, güvenilirliğini ve gereksinimlere uygunluğunu garanti altına almak için kapsamlı test ve uygunluk kontrolleri yapılır. Bu süreç, farklı seviyelerde ve amaçlarla gerçekleştirilen testleri içerir. Test süreçleri ve uygunluk kontrolleri bu aşamada yapılır.

4. **GERÇEKLEŞTİRME AŞAMASI**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Gerçekleştirme, sistem geliştirme yaşam döngüsünün (SDLC) kritik aşamalarından biridir ve yeni sistemin operasyonel hale getirilmesi sürecini kapsar. Bu aşama, geliştirilen sistemin test edilmesi, onaylanması ve üretime alınması süreçlerini içerir.

**4.0. SİSTEM GERÇEKLEŞTİRME**

**4.1.  SONUÇLANDIRMA**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Sonuçlandırma süreci, sistem geliştirme projelerinin son aşamasında yapılan kritik faaliyetleri kapsar. Bu süreç, sistemin tam olarak hazır olduğunu garantileyen kapsamlı bir değerlendirme ve onay sürecidir

**4.1.1. ESKİ SİSTEMDEN YENİ SİSTEME GEÇİŞ**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Sistem geçişi, organizasyonlar için en kritik ve riskli süreçlerden biridir. Hayatımızın her alanında yapacak olduğumuz değişiklikler küçük dahi olsalar bizi korkuturlar prensibine paralel olarak, sistem geçişleri de dikkatli planlanması gereken süreçlerdir.

**4.1.2. UYGUNLUK TESTLERİ**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Uygunluk testleri, sistemin belirlenen gereksinimleri karşılayıp karşılamadığını doğrulayan kritik süreçlerdir. Bu testler, sistem testleri ve kabul testleri olmak üzere iki ana kategoride gerçekleştirilir.

**4.1.3. ONAY**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Onay süreci, sistem gerçekleştirme aşamasının son adımıdır ve sistemin üretime geçmesi için gerekli tüm onayların alınmasını kapsar.

5. **İZLEME VE DEĞERLENDİRME **

   **5.1. İZLEME**

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;İzleme, bir sistemin, uygulamanın veya altyapının sürekli olarak performansını, durumunu ve davranışını gözlemleme sürecidir. Amacı, potansiyel sorunları proaktif olarak tespit etmek, anormallikleri belirlemek ve sistemin sağlığı hakkında gerçek zamanlı, eyleme geçirilebilir bilgi sağlamaktır. Bu, sistemin mevcut durumu hakkında sürekli bir farkındalık yaratır ve olası aksaklıkların önceden belirlenmesine olanak tanır.

**5.2. DEĞERLENDİRME **

&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;&#32;Değerlendirme, izleme verilerini analiz ederek, belirlenen hedeflere ne kadar ulaşıldığını, sistemlerin veya süreçlerin ne kadar etkin çalıştığını, beklenen faydaların sağlanıp sağlanmadığını ve iyileştirme alanlarını belirleme sürecidir. İzlemeden elde edilen ham verilerle daha derinlemesine bir analiz, yorumlama ve yargılama yapılır. Bu süreç, stratejik kararlar almak için temel oluşturur.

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

&#32;&#9;Veri akışının incelenmesi, gereksiz ağ kullanımının tespit edilmesi

**6.6.6. ÖNBELLEK MEKANİZMALARININ EN İYİLENMESİ**

Sık kullanılan verilerin bellekte tutulması sisteminin iyileştirilmesi

**6.6.7. YÜK DENGELEME AYARLARININ GÖZDEN GEÇİRİLMESİ**

&#32;&#9;Sistem yükünün sunucular arasında eşit dağılımının sağlanması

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

&#32;&#9;Sistem bileşenlerinin görsel temsillerinin güncel hale getirilmesi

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

&#32;Proje boyunca kalite seviyesinin sürekli izlenmesi

**7.2.5. HATA YÖNETİMİ**

Tespit edilen hataların nasıl kategorilendirileceği ve çözüleceğinin planlanması

&#32;&#32;

&#32;
