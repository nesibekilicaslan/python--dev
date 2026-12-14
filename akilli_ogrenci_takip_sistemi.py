import csv
import os

DOSYA = "ogrenciler.csv"
SINIR = 10


class Ogrenci:
    def __init__(self, no, ad, vize=0.0, final=0.0, devamsizlik=0):
        self.no, self.ad = str(no).strip(), ad.strip()
        self.vize, self.final, self.devamsizlik = float(vize), float(final), int(devamsizlik)

    def ortalama(self):
        return round(self.vize * 0.4 + self.final * 0.6, 1)

    def durum(self):
        if self.devamsizlik >= SINIR:
            return "KALDI (Devamsızlık)"
        return "KALDI (Not Yetersiz)" if self.ortalama() < 50 else "GEÇTİ"


def sayi_al(mesaj, ondalik=False):
    while True:
        try:
            d = float(input(mesaj)) if ondalik else int(input(mesaj))
            if (ondalik and 0 <= d <= 100) or (not ondalik and d >= 0):
                return d
        except ValueError:
            pass
        print("Hatalı giriş, tekrar deneyin.")


def yukle():
    liste = []
    if os.path.exists(DOSYA):
        with open(DOSYA, "r", newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                liste.append(Ogrenci(r["no"], r["ad"], r["vize"], r["final"], r["devamsizlik"]))
    return liste


def kaydet(liste):
    with open(DOSYA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["no", "ad", "vize", "final", "devamsizlik"])
        w.writeheader()
        for o in liste:
            w.writerow({"no": o.no, "ad": o.ad, "vize": o.vize, "final": o.final, "devamsizlik": o.devamsizlik})


def ekle(liste):
    o = Ogrenci(
        input("No: ").strip(),
        input("Ad Soyad: ").strip(),
        sayi_al("Vize (0-100): ", True),
        sayi_al("Final (0-100): ", True),
        sayi_al("Devamsızlık (Saat): ", False),
    )
    liste.append(o)
    kaydet(liste)
    print(f"Eklendi -> Ortalama: {o.ortalama()} | Durum: {o.durum()}")


def listele(liste):
    if not liste:
        print("Kayıt yok.")
        return
    print("\nNo     | Ad Soyad        | Ort.  | Devam | Durum")
    print("-" * 58)
    for o in liste:
        print(f"{o.no:<6} | {o.ad:<15} | {o.ortalama():<5} | {o.devamsizlik:<3} sa| {o.durum()}")


def main():
    liste = yukle()
    while True:
        print("\n1. Öğrenci Ekle\n2. Öğrencileri Listele\n3. Çıkış")
        s = input("Seçim: ").strip()
        if s == "1":
            ekle(liste)
        elif s == "2":
            listele(liste)
        elif s == "3":
            kaydet(liste)
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()