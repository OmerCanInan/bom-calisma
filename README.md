# BOM: acil çağrı metninin işlemcide sınıflandırılması

Kurgusal bir 112 çağrısının metninden olay türünü (18 tür) ve 0-100 arası anlam puanını bulur. Hesap,
bu proje için tasarlanan RISC-V tabanlı bir işlemcinin simülatöründe, assembly programıyla yapılır.
Ders projesidir; gerçek çağrı ya da kişi verisi içermez.

```
çağrı metni → bge-m3 (1024 sayı) → 128 adet 8 bitlik sayı → işlemci simülatörü (assembly) → tür + puan
```

## Kurulum ve çalıştırma

```
uv sync                                               # bağımlılıklar
uv run python -m bom_calisma.servis                   # servis: http://127.0.0.1:8100
uv run python tests/dene_servis.py                    # ikinci pencerede: örnek çağrılar
uv run python -m bom_calisma.program_karsilastirma    # üç programın çevrim ölçümü
uv run python -m bom_calisma.simulator program/agirlik_kopyala.asm --boru   # boru hattı şeması
```

İlk çalıştırmada bge-m3 modeli bir kez indirilir. Testlerin ve ölçümün çoğu `veri/onbellek/` klasörünü
ister; yoksa `uv run python hazirlik/vektor_hazirla.py` ile üretilir.

## Üç program (bir çağrı, 25 doğrulama çağrısının ortalaması)

| Program | Dosya | Çevrim | Komut | Veri belleği okuması |
|---|---|---|---|---|
| Standart | `program/siniflandir_risc.asm` | 16.424 | 16.371 | 4.627 |
| Dört çarpımlı (`dot4`) | `program/siniflandir_hibrit.asm` | 4.328 | 4.275 | 1.171 |
| Satır nöronlu (`noron`), varsayılan | `program/siniflandir_noron.asm` | 871 | 226 | 595 |

Üçü de Python hesabıyla birebir aynı 18 skoru verir. Satır nöronunun ağırlıkları açılışta bir kez
kopyalanır (`program/agirlik_kopyala.asm`, 2.317 çevrim).

## Klasörler

| Klasör | İçinde ne var |
|---|---|
| `src/bom_calisma/assembler.py` | Assembly metnini makine koduna çevirir |
| `src/bom_calisma/simulator/` | Bellek, tek çevrimli işlemci, 5 aşamalı boru hattı, dallanma tahmini, satır nöronu |
| `src/bom_calisma/servis.py`, `servis_kaydi.py` | HTTP servisi ve metinsiz kayıt |
| `src/bom_calisma/python_siniflandirici.py` | Aynı hesabın Python karşılığı (hakem ve yedek) |
| `program/` | Assembly programları |
| `ayarlar/` | Komut seti, simülatör ayarları, servis sözleşmesi |
| `hazirlik/`, `veri/` | Vektör hazırlığı, eğitim, kurgusal çağrılar, model dosyaları |
| `tests/` | Testler: her dosya tek başına çalışır, `uv run python tests/<dosya>.py` |
| `sonuclar/` | Ölçüm sonuçları |
| `verilog/` | İşlemcinin donanım tarifi (nöron hariç) |

## Gizlilik

Çağrı metni saklanmaz ve kayda yazılmaz. `kayit/servis_kaydi.jsonl` yalnızca zaman, süre, program,
hesabın yeri, olay türü ve hata kodunu tutar. Servise yalnızca bu bilgisayardan erişilir.
