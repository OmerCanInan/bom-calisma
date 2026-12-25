# BOM: acil çağrı metninin işlemcide sınıflandırılması

Kurgusal bir 112 çağrısının metninden olay türünü (18 tür) ve 0-100 arası anlam puanını bulur. Hesap,
bu proje için tasarlanan RISC-V tabanlı bir işlemcinin simülatöründe, assembly programıyla yapılır.
Ders projesidir; gerçek çağrı ya da kişi verisi içermez.

```
çağrı metni → bge-m3 (1024 sayı) → 128 adet 8 bitlik sayı → işlemci simülatörü (assembly) → tür + puan
```

## Kurulum ve çalıştırma

Gerekenler: Python 3.12 ya da üstü ve [uv](https://docs.astral.sh/uv/). Ekran kartı zorunlu değildir; NVIDIA kart
varsa dil modeli onda, yoksa işlemcide çalışır.

1. Bağımlılıkları kur. PyTorch'un ekran kartı sürümü indiği için birkaç GB yer ister.

   ```
   uv sync
   ```

2. Servisi başlat. İlk açılışta bge-m3 modeli bir kez indirilir. Pencerede "bge-m3 yüklendi ve ısındı" yazınca hazırdır.

   ```
   uv run python -m bom_calisma.servis
   ```

   Kısa yolu: `uv run bom-calisma`

3. İkinci bir pencerede örnek çağrıları gönder.

   ```
   uv run python tests/dene_servis.py
   ```

Model indikten sonra internet gerekmez. İnternete hiç bakılmaması için `.env.example` dosyasını `.env` adıyla
kopyala; içindeki `HF_HUB_OFFLINE=1` bunu sağlar. Bu ayar modelin ilk indirilmesini de engeller, o yüzden önce 2. adımı yap.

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
