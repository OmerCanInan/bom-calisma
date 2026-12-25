"""Dallanma tahmincileri ve hedef tamponu.

Sorun: dallanma EX'te çözülür. O ana kadar arkasından 2 komut getirilmiştir. Tahmin yoksa hep
"alınmayacak" varsayılır; döngünün geri dönen dallanması her turda alındığı için her turda 2 çevrim
çöpe gider (sınıflandırmada ~4.600 çevrim).

Çözüm: IF aşamasında, komutu getirirken "bu bir dallanma mı, alınacak mı, nereye gidecek?" diye
tahmin et ve oradan getirmeye devam et. EX'te gerçek sonuç belli olunca:
  tahmin doğru  → hiçbir şey kaybolmaz
  tahmin yanlış → 2 komut çöpe, doğru adresten devam (eski durumdaki ceza)

İki parça:
  HedefTamponu (BTB): "bu adresteki komut daha önce dallanmıştı, hedefi şuydu" (nereye?)
  Yön tahmincisi:     "bu sefer alınacak mı?" (yok / 2bit)
"""

# NE İŞE YARAR: Dallanma/atlama komutlarının hedef adreslerini hatırlar (Branch Target Buffer).
#   IF aşamasında komut henüz çözülmemiştir; yalnızca adresine bakarak "burada bir dallanma var,
#   hedefi X" bilgisini buradan alırız.
# KULLANAN: BoruHatti (IF'te bul, EX'te yaz).
class HedefTamponu:
    def __init__(self, boyut: int):
        self.boyut = boyut
        self.tablo = [None] * boyut          # her satır: (pc, hedef, tür)  tür: "dal" | "atla"

    def _satir(self, pc):
        return (pc >> 2) % self.boyut

    def bul(self, pc):
        e = self.tablo[self._satir(pc)]
        return e if e is not None and e[0] == pc else None     # etiket (pc) tutmazsa başka komuttur

    def yaz(self, pc, hedef, tur):
        self.tablo[self._satir(pc)] = (pc, hedef, tur)


# NE İŞE YARAR: Tahmin yok: hep "alınmayacak" (Adım 6'daki davranış).
class TahminYok:
    ad = "yok"

    def tahmin(self, pc) -> bool:
        return False

    def guncelle(self, pc, alindi: bool):
        pass


# NE İŞE YARAR: 2-bit doygun sayaç. Her dallanma adresi için 0..3 arası bir sayaç:
#   0 güçlü alınmaz, 1 zayıf alınmaz, 2 zayıf alınır, 3 güçlü alınır.  ≥ 2 ise "alınacak".
#   Alındıkça artar, alınmadıkça azalır; tek bir sürpriz (döngü çıkışı) kararı hemen değiştirmez.
class IkiBit:
    ad = "2bit"

    def __init__(self, tablo_boyutu: int, baslangic: int):
        self.boyut = tablo_boyutu
        self.sayac = [baslangic] * tablo_boyutu

    def tahmin(self, pc) -> bool:
        return self.sayac[(pc >> 2) % self.boyut] >= 2

    def guncelle(self, pc, alindi: bool):
        i = (pc >> 2) % self.boyut
        self.sayac[i] = min(3, self.sayac[i] + 1) if alindi else max(0, self.sayac[i] - 1)


# NE İŞE YARAR: simulator.json'daki ayara göre tahminciyi kurar.
# KULLANAN: BoruHatti.
def tahminci_olustur(yontem: str, ayar: dict):
    if yontem == "yok":
        return TahminYok()
    if yontem == "2bit":
        return IkiBit(ayar["2bit"]["tablo_boyutu"], ayar["2bit"]["baslangic"])
    raise ValueError(f"bilinmeyen tahmin yöntemi '{yontem}' (yok / 2bit)")
