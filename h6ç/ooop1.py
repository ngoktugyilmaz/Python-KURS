
class ilan():
    adi = "3KatlıEv"

ilan1 = ilan() # Urun sınıfından/tipinden urun1 nesnesini tanımlama
print(ilan1.adi)
class ev():
    def __init__(self,metrekare,odaS,basL):
        self.Baslık=basL
        self.mKare=metrekare
        self.OdaS=odaS
    def bilgiVer(bilgi):
        return f"\n\nİlan bilgileri:\nBaşlığı\t:{bilgi.Baslık}\nMetreKaresi\t:{bilgi.mKare}\nOdaSayısı:\t{bilgi.OdaS}"

           

class Kev(ev):
    def __init__(self,metrekare,odaS,dep,ruhS,basL):
        super().__init__(metrekare,odaS,basL)
        self.Depozito=dep
        self.ruhsat=ruhS
class Sev(ev):
    def __init__(self,metrekare,odaS,yer,fiyat,basL):
        super().__init__(metrekare,odaS,basL)
        self.f=fiyat
        self.y=yer
ilan2=Kev(140,"3+1","5000TL","Var","Merkezi Konumlu Ev")        
ilan3=Sev(150,"2+1","Bornova/Çiçek Mah/No:3","3.500.000TL","Deniz Kenarı Ev")
x=ilan3.bilgiVer()
print(x)
