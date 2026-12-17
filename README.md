import csv
import os
import tkinter as tk
from tkinter import messagebox, ttk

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


# --- BURADAN AŞAĞISI ARAYÜZ ---

class OgrenciArayuz:
    def __init__(self, root):
        self.root = root
        self.root.title("Öğrenci Takip Sistemi")
        self.root.geometry("740x460")
        self.liste = yukle()

        form = ttk.LabelFrame(root, text="Öğrenci Ekle", padding=10)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="No:").grid(row=0, column=0, padx=4, pady=4)
        self.e_no = ttk.Entry(form, width=10)
        self.e_no.grid(row=0, column=1, padx=4, pady=4)

        ttk.Label(form, text="Ad Soyad:").grid(row=0, column=2, padx=4, pady=4)
        self.e_ad = ttk.Entry(form, width=20)
        self.e_ad.grid(row=0, column=3, padx=4, pady=4)

        ttk.Label(form, text="Vize:").grid(row=0, column=4, padx=4, pady=4)
        self.e_vize = ttk.Entry(form, width=8)
        self.e_vize.grid(row=0, column=5, padx=4, pady=4)

        ttk.Label(form, text="Final:").grid(row=1, column=0, padx=4, pady=4)
        self.e_final = ttk.Entry(form, width=10)
        self.e_final.grid(row=1, column=1, padx=4, pady=4)

        ttk.Label(form, text="Devamsızlık:").grid(row=1, column=2, padx=4, pady=4)
        self.e_devam = ttk.Entry(form, width=10)
        self.e_devam.grid(row=1, column=3, padx=4, pady=4)

        ttk.Button(form, text="Ekle", command=self.arayuz_ekle).grid(row=1, column=5, padx=4, pady=4)

        sutunlar = ("no", "ad", "ort", "devam", "durum")
        self.tablo = ttk.Treeview(root, columns=sutunlar, show="headings", height=12)
        self.tablo.heading("no", text="No")
        self.tablo.heading("ad", text="Ad Soyad")
        self.tablo.heading("ort", text="Ortalama")
        self.tablo.heading("devam", text="Devamsızlık")
        self.tablo.heading("durum", text="Durum")
        self.tablo.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.arayuz_listele()

    def arayuz_ekle(self):
        try:
            no = self.e_no.get().strip()
            ad = self.e_ad.get().strip()
            vize = float(self.e_vize.get().strip().replace(",", "."))
            final = float(self.e_final.get().strip().replace(",", "."))
            devam = int(self.e_devam.get().strip())

            if not no or not ad or not (0 <= vize <= 100) or not (0 <= final <= 100) or devam < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Hata", "Bilgileri kontrol edin (Vize/Final 0-100, Devamsızlık >= 0).")
            return

        o = Ogrenci(no, ad, vize, final, devam)
        self.liste.append(o)
        kaydet(self.liste)
        self.arayuz_listele()

        for kutu in (self.e_no, self.e_ad, self.e_vize, self.e_final, self.e_devam):
            kutu.delete(0, "end")

    def arayuz_listele(self):
        for item in self.tablo.get_children():
            self.tablo.delete(item)
        for o in self.liste:
            self.tablo.insert("", "end", values=(o.no, o.ad, o.ortalama(), f"{o.devamsizlik} sa", o.durum()))


if __name__ == "__main__":
    pencere = tk.Tk()
    OgrenciArayuz(pencere)
    pencere.mainloop()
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
