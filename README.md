# BOM: acil çağrı metninin işlemcide sınıflandırılması

Kurgusal bir 112 çağrısının metninden olay türünü (18 tür) ve 0-100 arası anlam puanını bulur. Hesap,
bu proje için tasarlanan RISC-V tabanlı bir işlemcinin simülatöründe, assembly programıyla yapılır.
Ders projesidir; gerçek çağrı ya da kişi verisi içermez.

```
çağrı metni → bge-m3 (1024 sayı) → 128 adet 8 bitlik sayı → işlemci simülatörü (assembly) → tür + puan
```

## Kurulum (sıfırdan)

Gerekenler:

| Ne | Ne kadar / hangisi |
|---|---|
| İşletim sistemi | 64 bit Windows 10/11 ya da Linux; Apple işlemcili Mac (macOS 14+). Intel Mac ve ARM Windows'ta PyTorch paketi yoktur |
| Disk | Yaklaşık 10 GB boş yer (paketler 4 GB, dil modeli 4,5 GB'a kadar) |
| Bellek | 8 GB önerilir |
| İnternet | Yalnızca kurulumda ve modelin ilk indirilişinde |
| Ekran kartı | Zorunlu değil. NVIDIA kart varsa kullanılır, yoksa her şey işlemcide çalışır |

Python'u, CUDA'yı ya da Git'i ayrıca kurmak gerekmez: Python'u `uv` indirir, CUDA kütüphaneleri PyTorch ile gelir.

Proje bu ortamda kurulup denendi: Windows, NVIDIA RTX 3050 (4 GB). Linux ve macOS adımları denenmedi.

### 1. uv'yi kur

Windows (PowerShell):

```
winget install --id=astral-sh.uv -e
```

`winget` tanınmıyorsa:

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Linux ve macOS:

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Sonra pencereyi kapatıp yeni bir pencere aç** ve denetle. Sürüm numarası yazmalıdır:

```
uv --version
```

### 2. Yalnızca Windows: Visual C++ paketini kur

PyTorch bunu ister. Çoğu bilgisayarda vardır; kuruluysa komut bir şeyi bozmaz.

```
winget install --id=Microsoft.VCRedist.2015+.x64 -e
```

`winget` yoksa: https://aka.ms/vc14/vc_redist.x64.exe

### 3. Projeyi aç

Zip'i `C:\` gibi kısa bir yola aç ve PowerShell'de `pyproject.toml` dosyasının bulunduğu klasöre gir. Bundan sonraki
bütün komutlar bu klasörde çalıştırılır.

```
cd C:\bom-calisma
```

Klasör sende başka bir yerdeyse o yolu yaz (GitHub'dan inen zip'te adı `bom-calisma-main` olur).

Git kuruluysa zip yerine: `git clone https://github.com/OmerCanInan/bom-calisma`

### 4. Paketleri kur

```
uv sync
```

Gerekiyorsa Python 3.12 de bu adımda iner. Yarıda kesilirse aynı komutu yeniden çalıştır.

### 5. Kurulumu dene (dil modeli inmeden)

```
uv run python -m bom_calisma.program_karsilastirma
```

Üç program işlemcide çalışır ve çevrimleri yazılır: 16,424 / 4,328 / 871. Bu tabloyu gördüysen işlemci kısmı hazırdır.

### 6. Servisi başlat

```
uv run bom-calisma
```

İlk açılışta bge-m3 modeli iner (en az 2,3 GB); internet hızına göre uzun sürebilir. **"bge-m3 yüklendi ve ısındı"**
yazınca hazırdır. Yanındaki `cihaz: cuda` ekran kartını, `cihaz: cpu` işlemciyi gösterir. Pencereyi açık bırak.
Sonraki açılışlar yaklaşık 30 saniye sürer. Durdurmak için Ctrl+C.

### 7. Çağrı gönder

İkinci bir pencerede, yine proje klasöründe:

```
uv run python tests/dene_servis.py          # 6 hazır örnek
uv run python tests/dene_servis.py -e       # kendi cümleni yaz; boş satır kapatır
```

Her satırda olay türü, puan ve `simulator` yazmalıdır.

### İnternetsiz kullanım

Model bir kez indikten sonra internet gerekmez. İnternete hiç bakılmaması için ayar dosyasını kopyala:

```
Copy-Item .env.example .env        # Linux ve macOS: cp .env.example .env
```

**Bunu 6. adımdan önce yapma:** dosyadaki `HF_HUB_OFFLINE=1` modelin ilk indirilişini de engeller.

## Sorun çıkarsa

| Belirti | Neden | Çözüm |
|---|---|---|
| `uv` tanınmıyor | Pencere kurulumdan önce açılmış | Pencereyi kapatıp yenisini aç; olmazsa bilgisayarı yeniden başlat |
| `No pyproject.toml found` ya da `No module named bom_calisma` | Yanlış klasör | `pyproject.toml` dosyasının olduğu klasöre gir |
| `WinError 126`, `WinError 1114` ya da `c10.dll` hatası | Visual C++ paketi yok | 2. adımı yap, yeni pencere aç |
| `WinError 10048`, 8100 adresi kullanımda | Servis başka bir pencerede açık | O pencerede Ctrl+C |
| `SERVİS HAZIR DEĞİL` ve model bulunamadı | Model inmeden `.env` kopyalanmış ya da internet yok | `.env` dosyasını sil, internete bağlan, servisi yeniden başlat |
| `no kernel image` ya da `CUDA out of memory` | Kart eski (GTX 10 serisi ve öncesi) ya da belleği yetmiyor | Ekran kartını kapat (aşağıda) |
| NVIDIA kart var ama `cihaz: cpu` yazıyor | Sürücü eski | Çalışmaya engel değil; istersen NVIDIA sürücüsünü güncelle (580 ya da üstü) |
| İndirme yarıda kaldı | Bağlantı koptu | Aynı komutu yeniden çalıştır |
| Sertifika (`certificate`) hatası | Okul ya da kurum ağı | Başka bir ağ dene, örneğin telefonun interneti |

Ekran kartını kapatıp işlemcide çalıştırmak (yalnızca o pencere için geçerlidir):

```
$env:CUDA_VISIBLE_DEVICES="-1"; uv run bom-calisma
```

Linux ve macOS: `CUDA_VISIBLE_DEVICES=-1 uv run bom-calisma`

## Servis

Adres `http://127.0.0.1:8100`. `POST /siniflandir` sınıflandırır, `GET /saglik` durumu bildirir
(`hazir`, `yukleniyor`, `model_yok`). Alanların tamamı `ayarlar/sozlesme.json` içindedir.

```
istek:  {"cagri_id": "T0007", "metin": "Karşı binada yangın var, üst katlardan duman geliyor."}
cevap:  {"cagri_id": "T0007", "durum": "tamam", "metin": "…", "olay_turu": "yangin", "anlam_puani": 90,
         "cevrim_sayisi": 869, "hesaplayan": "simulator"}
```

İstekte `mimari` alanıyla program seçilebilir: `noron` (varsayılan), `hibrit`, `risc` ya da `python`.
Simülatör hata verirse aynı hesap Python'da yapılır ve `hesaplayan` alanında `python` yazar.

## Testler ve ölçümler

```
uv run python tests/test_servis.py                    # her test dosyası tek başına çalışır
uv run python tests/yuk_testi.py --n 200              # açık servise 200 çağrı, cevap süresi (varsayılan 10.000)
uv run python -m bom_calisma.program_karsilastirma    # üç programın çevrim ölçümü
uv run python -m bom_calisma.yuk_senaryolari          # normal gün ve afet günü çevrim toplamları
uv run python -m bom_calisma.simulator program/agirlik_kopyala.asm --boru   # boru hattı şeması
```

10 test dosyasında 221 denetim vardır. Bunların 16'sı makine kodunu ve sonuçları RARS ile karşılaştırır; Java ve
`araclar/rars1_6.jar` ister, yoksa atlanır.

Bilerek çalıştırılmaması gereken iki betik:

- `bom_calisma.son_test_olcumu`: test bölümünü ölçer. Bu bölüm bir kez açılmıştır, ayar için kullanılmaz.
- `hazirlik/vektor_hazirla.py`: dönüşüm dosyasını (`pca.npz`) yeniden yazar. Ardından
  `hazirlik/siniflandirici_egit.py` ile model de yeniden eğitilmelidir.

## Üç program (bir çağrı, 25 doğrulama çağrısının ortalaması)

| Program | Dosya | Çevrim | Komut | Veri belleği okuması |
|---|---|---|---|---|
| Standart | `program/siniflandir_risc.asm` | 16.424 | 16.371 | 4.627 |
| Dört çarpımlı (`dot4`) | `program/siniflandir_hibrit.asm` | 4.328 | 4.275 | 1.171 |
| Satır nöronlu (`noron`), varsayılan | `program/siniflandir_noron.asm` | 871 | 226 | 595 |

Üçü de Python hesabıyla birebir aynı 18 skoru verir. Satır nöronunun ağırlıkları açılışta bir kez
kopyalanır (`program/agirlik_kopyala.asm`, 2.317 çevrim). Test bölümünde olay türü doğruluğu %97,4'tür
(192'de 187); 108 kritik çağrının 106'sı yakalanmıştır. Çağrılar kurgusaldır, sahadaki başarıyı göstermez.

## Klasörler

| Klasör | İçinde ne var |
|---|---|
| `src/bom_calisma/assembler.py` | Assembly metnini makine koduna çevirir |
| `src/bom_calisma/simulator/` | Bellek, tek çevrimli işlemci, 5 aşamalı boru hattı, dallanma tahmini, satır nöronu |
| `src/bom_calisma/servis.py`, `servis_kaydi.py` | HTTP servisi ve metinsiz kayıt |
| `src/bom_calisma/python_siniflandirici.py`, `tam_sayi_islemleri.py` | Aynı hesabın Python karşılığı (hakem ve yedek) |
| `src/bom_calisma/program_karsilastirma.py`, `yuk_senaryolari.py`, `son_test_olcumu.py` | Ölçümler |
| `program/` | Assembly programları |
| `ayarlar/` | Komut seti, simülatör ayarları, servis sözleşmesi |
| `hazirlik/` | Bir kez çalışan işler: boyut küçültme ve model eğitimi |
| `veri/` | Olay türleri, kurgusal çağrılar, model dosyaları, hazır vektörler |
| `tests/` | Testler: her dosya tek başına çalışır, `uv run python tests/<dosya>.py` |
| `sonuclar/` | Ölçüm sonuçları |
| `verilog/` | İşlemcinin donanım tarifi (nöron hariç) |

## Gizlilik

Çağrı metni saklanmaz ve kayda yazılmaz. `kayit/servis_kaydi.jsonl` yalnızca zaman, süre, program,
hesabın yeri, olay türü ve hata kodunu tutar. Servise yalnızca bu bilgisayardan erişilir.
