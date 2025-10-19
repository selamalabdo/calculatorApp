def sayi_al():
    while True:
        try:
            return float(input("📥 Bir sayı girin: "))
        except ValueError:
            print("⚠ Geçerli bir sayı girin!")

def iki_sayi_al():
    while True:
        try:
            a = float(input("📥 Birinci sayıyı girin: "))
            b = float(input("📥 İkinci sayıyı girin: "))
            return a, b
        except ValueError:
            print("⚠ Geçerli sayılar girin!")

def kaydet(gecmis, islem, sonuc):
    kayit = f"{islem} = {sonuc}"
    gecmis.append(kayit)
    with open("gecmis.txt", "a", encoding="utf-8") as f:
        f.write(kayit + "\n")

def gecmisi_goster(gecmis):
    if not gecmis:
        print("📂 Henüz bir işlem yapılmadı.")
    else:
        print("\n📜 İşlem Geçmişi:")
        for i, item in enumerate(gecmis, 1):
            print(f"{i}. {item}")

def gecmisi_temizle(gecmis):
    gecmis.clear()
    open("gecmis.txt", "w").close()
    print("🧹 Geçmiş temizlendi.")
