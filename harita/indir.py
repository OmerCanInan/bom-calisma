"""Erzurum harita verisini OpenStreetMap'ten (Overpass API) indirir.

Çalıştırma (repo kökünde):  uv run harita/indir.py

Yalnızca Python standart kütüphanesi kullanılır (ek paket gerekmez).
İki dosya üretir:
  harita/veri/erzurum_yollar.json   -> araç yolları (way + node), graf için
  harita/veri/erzurum_birimler.json -> hastane, polis, itfaiye, ambulans istasyonu

Veri lisansı: OpenStreetMap, ODbL. Haritada "© OpenStreetMap katkıcıları"
atfı gösterilmelidir.
"""

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

# Erzurum şehir merkezi ve çevresi (Yakutiye, Palandöken, Aziziye/Ilıca dahil)
# (güney, batı, kuzey, doğu)
KUTU = (39.84, 41.08, 39.97, 41.40)

SUNUCULAR = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]

# Araçların kullanabildiği yol türleri (yaya yolları, patikalar hariç)
YOL_TURLERI = (
    "motorway|trunk|primary|secondary|tertiary|unclassified|residential|"
    "living_street|service|motorway_link|trunk_link|primary_link|"
    "secondary_link|tertiary_link"
)

kutu = ",".join(str(x) for x in KUTU)

SORGU_YOLLAR = f"""
[out:json][timeout:180];
way["highway"~"^({YOL_TURLERI})$"]({kutu});
(._;>;);
out body;
"""

SORGU_BIRIMLER = f"""
[out:json][timeout:120];
(
  nwr["amenity"="hospital"]({kutu});
  nwr["amenity"="police"]({kutu});
  nwr["amenity"="fire_station"]({kutu});
  nwr["emergency"="ambulance_station"]({kutu});
);
out center tags;
"""


def sorgula(sorgu):
    veri = urllib.parse.urlencode({"data": sorgu}).encode()
    for adres in SUNUCULAR:
        for deneme in range(3):
            try:
                istek = urllib.request.Request(
                    adres, data=veri,
                    headers={"User-Agent": "BOM-VY-112-ogrenci-projesi/1.0"},
                )
                with urllib.request.urlopen(istek, timeout=240) as yanit:
                    metin = yanit.read().decode("utf-8")
                try:
                    return json.loads(metin)
                except json.JSONDecodeError:
                    # Sunucu meşgulken JSON yerine HTML hata sayfası döndürebilir
                    print(f"  {adres}: JSON değil, yanıtın başı: {metin[:120]!r}")
            except Exception as hata:  # ağ hatası, zaman aşımı, sunucu meşgul
                print(f"  {adres} deneme {deneme + 1} başarısız: {hata}")
            time.sleep(10 * (deneme + 1))  # 10, 20, 30 sn bekle
    sys.exit("Hiçbir Overpass sunucusuna ulaşılamadı. Biraz bekleyip tekrar deneyin;\n"
             "inmiş dosyalar tekrar indirilmez.")


def var_mi(ad):
    yol = Path(__file__).parent / "veri" / ad
    if yol.exists() and yol.stat().st_size > 0:
        print(f"  {ad} zaten var, atlanıyor (yeniden indirmek için dosyayı silin)")
        return True
    return False


def kaydet(ad, veri):
    klasor = Path(__file__).parent / "veri"
    klasor.mkdir(exist_ok=True)
    yol = klasor / ad
    yol.write_text(json.dumps(veri, ensure_ascii=False), encoding="utf-8")
    print(f"  kaydedildi: {yol} ({yol.stat().st_size // 1024} KB)")


def main():
    print("Yollar indiriliyor (bir-iki dakika sürebilir)...")
    if not var_mi("erzurum_yollar.json"):
        yollar = sorgula(SORGU_YOLLAR)
        elemanlar = yollar.get("elements", [])
        yol_sayisi = sum(1 for e in elemanlar if e["type"] == "way")
        dugum_sayisi = sum(1 for e in elemanlar if e["type"] == "node")
        print(f"  {yol_sayisi} yol, {dugum_sayisi} düğüm")
        kaydet("erzurum_yollar.json", yollar)

    print("Acil birimler indiriliyor...")
    if not var_mi("erzurum_birimler.json"):
        birimler = sorgula(SORGU_BIRIMLER)
        sayac = {}
        for e in birimler.get("elements", []):
            etiket = e.get("tags", {})
            tur = etiket.get("amenity") or etiket.get("emergency")
            sayac[tur] = sayac.get(tur, 0) + 1
        print(f"  {sayac}")
        kaydet("erzurum_birimler.json", birimler)

    bilgi = {
        "kaynak": "OpenStreetMap (Overpass API)",
        "lisans": "ODbL - © OpenStreetMap katkıcıları",
        "kutu_guney_bati_kuzey_dogu": KUTU,
        "indirme_zamani": time.strftime("%Y-%m-%d %H:%M"),
    }
    kaydet("bilgi.json", bilgi)
    print("Tamam.")


if __name__ == "__main__":
    main()
