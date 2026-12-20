yetki=input("Kimsiniz?")
class Ogrenci():
    def __init__(self,adi,nu,tel):
        self.adi=adi
        self.nu=nu
        self.__tel=tel
    def __str__(self):
        if yetki=="İdareci":
            self.__tel=self.__tel
        else:
            self.__tel="*******"+self.__tel[-3:]
        return f"{ogrenci1.adi}\t{ogrenci1.nu}\t{ogrenci1.__tel}"
            
ogrenci1=Ogrenci("Nihat","334","5347166012")
ogrenci2=Ogrenci("Ali","434","5530243223")
print(ogrenci1)