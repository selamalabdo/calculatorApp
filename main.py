from operations import *
from utils import *

def hesapla(secim, gecmis):
    if secim == 1:
        a, b = iki_sayi_al()
        sonuc = toplama(a, b)
        kaydet(gecmis, f"{a} + {b}", sonuc)
    elif secim == 2:
        a, b = iki_sayi_al()
        sonuc = cikarma(a, b)
        kaydet(gecmis, f"{a} - {b}", sonuc)
    elif secim == 3:
        a, b = iki_sayi_al()
        sonuc = carpma(a, b)
        kaydet(gecmis, f"{a} * {b}", sonuc)
    elif secim == 4:
        a, b = iki_sayi_al()
        sonuc = bolme(a, b)
        kaydet(gecmis, f"{a} / {b}", sonuc)
    elif secim == 5:
        a, b = iki_sayi_al()
        sonuc = us_alma(a, b)
        kaydet(gecmis, f"{a} ** {b}", sonuc)
    elif secim == 6:
        a, b = iki_sayi_al()
        sonuc = mod_alma(a, b)
        kaydet(gecmis, f"{a} % {b}", sonuc)
    elif secim == 7:
        a = sayi_al()
        sonuc = karekok(a)
        kaydet(gecmis, f"√{a}", sonuc)
    elif secim == 8:
        a = sayi_al()
        sonuc = faktoriyel(a)
        kaydet(gecmis, f"{a}!", sonuc)
    elif secim == 9:
        a = sayi_al()
        base = float(input("📥 Logaritma tabanı (varsayılan 10): ") or "10")
        sonuc = logaritma(a, base)
        kaydet(gecmis, f"log{base}({a})", sonuc)
    elif secim == 10:
        derece = float(input("📥 Derece girin: "))
        print("1 → Sin\n2 → Cos\n3 → Tan")
        trig_secim = int(input("Seçiminiz: "))
        sonuc = trigonometrik_fonksiyon(trig_secim, derece)
        kaydet(gecmis, f"trig({trig_secim}, {derece})", sonuc)
    else:
        print("⚠ Geçersiz seçim!")
        return
    print(f"✅ Sonuç: {sonuc}")

def main():
    gecmis = []
    while True:
        print("\n🔢 Gelişmiş Hesap Makinesi Menüsü")
        print("1 → Toplama")
        print("2 → Çıkarma")
        print("3 → Çarpma")
        print("4 → Bölme")
        print("5 → Üslü İşlem")
        print("6 → Mod Alma")
        print("7 → Karekök")
        print("8 → Faktöriyel")
        print("9 → Logaritma")
        print("10 → Trigonometrik Fonksiyonlar")
        print("11 → Geçmişi Görüntüle")
        print("12 → Geçmişi Temizle")
        print("0 → Çıkış")

        try:
            secim = int(input("Seçiminizi girin: "))
        except ValueError:
            print("⚠ Geçerli bir sayı girin!")
            continue

        if secim == 0:
            print("👋 Hesap makinesinden çıkılıyor...")
            break
        elif secim == 11:
            gecmisi_goster(gecmis)
        elif secim == 12:
            gecmisi_temizle(gecmis)
        else:
            hesapla(secim, gecmis)

if __name__ == "__main__":
    main()
