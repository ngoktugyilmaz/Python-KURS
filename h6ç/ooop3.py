
kullanici = "goktug_yilmaz@1gmail.com"
class Ilan():
  def __init__(self,bs, nu, ac): 
    self.bas = bs
    self.ino = nu
    self.ack = ac
  def __str__(xx): 
    return f"\n\nİlan bilgileri(__str__den):\nBaşlığı :\t{xx.bas}\nNumarası :\t{xx.ino}"
  def bilgiVer(bilgi):
    return f"\n\nİlan bilgileri(bilgiVer metodundan):\nBaşlığı\t:{bilgi.bas}\nNumarası\t:{bilgi.ino}"

class EvIlan(Ilan): 
  def __init__(self,bs, nu, ac, m2, kt, tc="TC yok"):
    super().__init__(bs, nu, ac)
    self.mt2 = m2
    self.kat = kt
    self.__tck = tc
  def bilgiVer(aa):
    aa.__tck=str(aa.__tck)
    if kullanici=="goktug_yilmaz@gmail.com":
      aa.__tck=aa.__tck
    else:
      aa.__tck=aa.__tck[:3]+"******"+aa.__tck[-2:]
    return f"\n\nİlan bilgileri(EvIlandaki bilgiVer metodundan):\nBaşlığı\t:{aa.bas}\nNumarası\t:{aa.ino}\nMetrekare\t:{aa.mt2}\nKat\t:{aa.kat}\nTCKN:{aa.__tck}"
        
class Araba(Ilan):
  def __init__(self, bs, nu, ac):
    super().__init__(bs, nu, ac)

class KiralikEvIlan(EvIlan):
  def __init__(self, bs, nu, ac, m2, kt, dp, tc):
    super().__init__(bs, nu, ac, m2, kt, tc)
    self.dep = dp

class SatilikEvIlan(EvIlan):
  def __init__(self,bs, nu, ac, m2, kt, rh):
    super().__init__(bs, nu, ac, m2, kt)
    self.ruh = rh

ilan1 = Ilan("Satılık temiz 318",321,"Araç 217binde ...") 
print(ilan1.bas, type(ilan1))
ilan2 = EvIlan("Yapılı, cadde üstü..",3242,"Okula 200mt, cadde üstü..",150,3)
ilan3 = KiralikEvIlan("Memura kiralık",2341,"Kombili, katta, eşyasız,..",120,6,20000,32443333222)
ilan4 = SatilikEvIlan("Sıfır bina kredili..",1341,"Yalımlı, kredili, 3+1 bağımsız..",120,7,"Evet")

print("ilan4:",ilan4)
print("ilan2:",ilan2)
print("ilan1.bilgiVer : ",ilan1.bilgiVer())
print("ilan2.bilgiVer : ",ilan2.bilgiVer())
print("ilan3.bilgiVer : ",ilan3.bilgiVer())
print("ilan4 Ruhsat durumu:",ilan4.ruh)
print("ilan3 Metrekaresi  :",ilan3.mt2)
