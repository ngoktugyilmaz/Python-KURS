# Dosya işlemleri tekrar ve proje iskeleti
def kaydet():
    dosya1 = open("hafta4ç/rehber.dat","a",encoding="utf8")
    ad =     input("Kaydedilecek adı girin     :")
    numara = input("Kaydedilecek numarayı girin:")
    dosya1.write(f"{ad};{numara}\n")
    dosya1.close()
    listele()

def listele():
    dosya1 = open("hafta4ç/rehber.dat","r",encoding="utf8")
    okunan = dosya1.readlines()
    # print(okunan)

    print("\n\nAdı Soyadı\t Numarası")
    print("════════════════════════════════")
    for satir in okunan:
        print(f"{satir.strip().split(";")},{satir.strip().split(";")}")

def sil():
    listele()
    silinmeyecekler=""
    dosya1 = open("hafta4ç/rehber.dat","r",encoding="utf8")
    okunan = dosya1.readlines()
    silinecek = input("Silmek istediğiniz isim veya numarayı girin:").lower()
    for satir in okunan:
        temizparcalanmis=satir.strip().split(";")
        print(temizparcalanmis,end="")
        if silinecek in temizparcalanmis[0].lower() or silinecek in temizparcalanmis[1]:
            print("Bu silinecek")
        else:
            print("Kalacak")
            silinmeyecekler += f"{temizparcalanmis[0]} ;{temizparcalanmis[1]}\n"
    dosya1.close()
    dosya2 = open("hafta4ç/rehber.dat","w",encoding="utf8")
    dosya2.write(silinmeyecekler)
    print("İstediğiniz kayıtlar silindi")
    listele()

def ara():
    durum = "yok"
    dosya1 = open("hafta4ç/rehber.dat","r",encoding="utf8")
    okunan = dosya1.readlines()
    silinecek = input("Aradığınız isim veya numarayı girin:").lower()
    for satir in okunan:
        temizparcalanmis=satir.strip().split(" ;")
        # print(temizparcalanmis,end="")
        if silinecek in temizparcalanmis[0].lower() or silinecek in temizparcalanmis[1]:
            print(f"Bulunan bilgi: \nAd: {temizparcalanmis[0]} Tel: {temizparcalanmis[1]}")
            durum = "bulundu"
    if durum == "yok": print("Kayıt bulunamadı.")

def duzelt():
    listele()
    yeniliste=""
    dosya1 = open("hafta4ç/rehber.dat","r",encoding="utf8")
    okunan = dosya1.readlines()
    duzelecek = input("Düzeltmek istediğiniz isim veya numarayı girin:").lower()
    for satir in okunan:
        temizparcalanmis=satir.strip().split(" ;")
        # print(temizparcalanmis,end="")
        if duzelecek in temizparcalanmis[0].lower() or duzelecek in temizparcalanmis[1]:
            print(f"Bu kayıt değişecek: {temizparcalanmis[0]}, {temizparcalanmis[0]}")
            temizparcalanmis[0] = input("Yeni adı girin     :")
            temizparcalanmis[1] = input("Yeni numarayı girin:")
        yeniliste += f"{temizparcalanmis[0]} ;{temizparcalanmis[1]}\n"
    dosya1.close()
    dosya2 = open("hafta4ç/rehber.dat","w",encoding="utf8")
    dosya2.write(yeniliste)
    dosya2.close()
    print("İstediğiniz kayıtlar düzeltildi")
    listele()

def rehbermenu():
    print("    REHBER MENU    ")
    print("═══════════════════")
    print(" 1-Kişi ekle       ")
    print(" 2-Kişi listele    ")
    print(" 3-Kişi sil        ")
    print(" 4-Kişi arama      ")
    print(" 5-Kişi düzeltme   ")
    print(" 9-Çıkış           ")
    print("  Seçiminiz?       ")
    secim = input()
    if secim == "1": kaydet()
    if secim == "2": listele()
    if secim == "3": sil()
    if secim == "4": ara()
    if secim == "5": duzelt()
    if secim == "9": print("Hoşçakalın");exit()
    rehbermenu()

rehbermenu()