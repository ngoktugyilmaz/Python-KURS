
class ilan():
    adi = "3KatlıEv"

ilan1 = ilan() # Urun sınıfından/tipinden urun1 nesnesini tanımlama
print(ilan1.adi)
class ev():
    def __init__(self,metrekare,odaS):
        self.mKare=metrekare
        self.OdaS=odaS
       
ev1=ev(125,5)
print(ev1.mKare,ev1.OdaS)
class Kev():
    def __init__(self,metrekare,odaS,dep,ruhS):
        self.mKare=metrekare
        self.OdaS=odaS
        self.Depozito=dep
        self.ruhsat=ruhS
class Sev():
    def __init__(self,metrekare,odaS,yer,fiyat):
        self.mKare=metrekare
        self.OdaS=odaS
        self.f=fiyat
        self.y=yer
ilan2=Kev(140,"3+1","5000TL","Var")        