with open("hafta4ç/rehber.dat","a",encoding="utf8") as dosya:
    ad=input("kaydedilecek ad:")
    nu=input("kaydedilecek numara:")
    dosya.write(f"{ad.lower()}-{nu}\n")    