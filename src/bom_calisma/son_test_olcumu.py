"""Son ölçüm (Adım 11): TEST bölümü (199 çağrı), BİR KEZ.

Çalıştırma:  uv run python -m bom_calisma.son_test_olcumu

Kural: Test bölümü projenin hiçbir aşamasında ayar yapmak için kullanılmadı (tek istisna: 18 Ara'da
T0007 bir kez yanlışlıkla sınıflandırıldı; hiçbir ayar değişmedi, Notion'da kayıtlı). Bu betik sistem
dondurulduktan sonra çalıştırılır; sonucuna göre hiçbir şey değiştirilmez.

Ne yapar: her test çağrısını servisin yolundan geçirir (önbellekteki bge-m3 vektörü → PCA + int8 →
hibrit program, boru hattı, 2-bit), sonucu Python hesabıyla birebir denetler, beklenen etiketlerle
karşılaştırır. Karşılaştırma için aynı ölçüler doğrulama bölümünde de hesaplanır.
Metin yazdırılmaz; yanlışlar yalnızca kimlik ve etiketle listelenir.
Çıktı: sonuclar/test_bolumu.json
"""

import json
from collections import Counter, defaultdict

import numpy as np

from .program_karsilastirma import Kosucu
from .python_siniflandirici import Donusturucu, Model, siniflandir
from .simulator.siniflandirma import KOK

SONUC_DOSYA = KOK / "sonuclar" / "test_bolumu.json"


def seviye(risk: int) -> str:
    return "KIRMIZI" if risk >= 75 else "TURUNCU" if risk >= 45 else "SARI"


def olc(k: Kosucu, model: Model, cagrilar: list) -> dict:
    tur_say = tur_dogru = renk = kirmizi = kacan = asiri = 0
    etiket = defaultdict(lambda: [0, 0])          # etiket → [renk uyumlu, toplam]
    yanlis, cevrim = [], []
    for c, x8 in cagrilar:
        r = k.calistir("hibrit", x8, yonlendirme=True, tahmin="2bit")
        p = siniflandir(model, x8)
        tur, puan = model.turler[r["kazanan"]], r["puan"]
        if r["skorlar"] != list(p["skorlar"]) or tur != p["olay_turu"] or puan != p["anlam_puani"]:
            raise AssertionError(f"{c['id']}: simülatör Python'dan farklı")
        cevrim.append(r["cevrim"])
        b = c["beklenen"]
        if b["olay_turu"] is not None:
            tur_say += 1
            tur_dogru += tur == b["olay_turu"]
        uyum = seviye(puan) == b["seviye"]
        renk += uyum
        for e in c["etiketler"]:
            etiket[e][0] += uyum
            etiket[e][1] += 1
        if b["seviye"] == "KIRMIZI":
            kirmizi += 1
            kacan += seviye(puan) != "KIRMIZI"
        if b["seviye"] == "SARI" and seviye(puan) == "KIRMIZI":
            asiri += 1
        if not uyum or (b["olay_turu"] is not None and tur != b["olay_turu"]):
            yanlis.append({"id": c["id"], "beklenen_tur": b["olay_turu"], "bulunan_tur": tur,
                           "beklenen_seviye": b["seviye"], "bulunan_seviye": seviye(puan), "puan": puan,
                           "etiketler": c["etiketler"]})
    n = len(cagrilar)
    return {"cagri": n, "tur_etiketli": tur_say, "tur_dogru": tur_dogru, "tur_dogrulugu": tur_dogru / tur_say,
            "renk_uyumu": renk / n, "kirmizi": kirmizi, "kacan_kirmizi": kacan, "sari_iken_kirmizi": asiri,
            "cevrim_ort": float(np.mean(cevrim)),
            "etiketler": {e: {"uyumlu": u, "toplam": t} for e, (u, t) in sorted(etiket.items())},
            "yanlislar": yanlis}


def main() -> None:
    cag = json.loads((KOK / "veri" / "test_cagrilari.json").read_text(encoding="utf-8"))["cagrilar"]
    ham = np.load(KOK / "veri" / "onbellek" / "ham_vektorler.npz")["vektorler"].astype(np.float32)
    d, model = Donusturucu.yukle(), Model.yukle()
    k = Kosucu(model)
    bolum = defaultdict(list)
    for j, c in enumerate(cag):
        bolum[c["bolum"]].append((c, d.vektore_cevir(ham[52 + j])))

    sonuc = {b: olc(k, model, bolum[b]) for b in ("dogrulama", "test")}
    D, T = sonuc["dogrulama"], sonuc["test"]
    print("Son ölçüm · hibrit program, boru hattı, 2-bit · her çağrı Python ile birebir denetlendi\n")
    print(f"{'':28}{'doğrulama':>12}{'TEST':>12}")
    print(f"{'çağrı':<28}{D['cagri']:>12}{T['cagri']:>12}")
    print(f"{'tür doğruluğu':<28}{100 * D['tur_dogrulugu']:>11.1f}%{100 * T['tur_dogrulugu']:>11.1f}%")
    print(f"{'renk uyumu':<28}{100 * D['renk_uyumu']:>11.1f}%{100 * T['renk_uyumu']:>11.1f}%")
    print(f"{'kaçan KIRMIZI':<28}{str(D['kacan_kirmizi']) + ' / ' + str(D['kirmizi']):>12}"
          f"{str(T['kacan_kirmizi']) + ' / ' + str(T['kirmizi']):>12}")
    print(f"{'SARI iken KIRMIZI (fazla)':<28}{D['sari_iken_kirmizi']:>12}{T['sari_iken_kirmizi']:>12}")
    print(f"{'çağrı başına çevrim':<28}{D['cevrim_ort']:>12,.0f}{T['cevrim_ort']:>12,.0f}")
    print("\nTEST, etikete göre renk uyumu:")
    for e, v in T["etiketler"].items():
        print(f"  {e:<20}{v['uyumlu']:>4} / {v['toplam']:<4} %{100 * v['uyumlu'] / v['toplam']:.0f}")
    print(f"\nTEST, yanlışlar ({len(T['yanlislar'])}):")
    for y in T["yanlislar"]:
        print(f"  {y['id']}  {str(y['beklenen_tur']):<18}→ {y['bulunan_tur']:<18}"
              f"{y['beklenen_seviye']:>8} → {y['bulunan_seviye']:<8} ({', '.join(y['etiketler'])})")
    SONUC_DOSYA.parent.mkdir(exist_ok=True)
    SONUC_DOSYA.write_text(json.dumps({"aciklama": "Adım 11 son ölçüm. Test bölümü bir kez açıldı (19 Ara).",
                                       **sonuc}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nkaydedildi: {SONUC_DOSYA.relative_to(KOK)}")


if __name__ == "__main__":
    main()
