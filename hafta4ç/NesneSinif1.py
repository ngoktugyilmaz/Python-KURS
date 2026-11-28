import turtle
class Sekil():
    def __init__(self,kenarsayisiG,kenaruzunluguG,renkG):
        self.kenarsayisi=kenarsayisiG
        self.kenaruzunlugu=kenaruzunluguG
        self.renk=renkG
    def ciz (self):
          
        for a in range(self.kenarsayisi):
            turtle.forward(self.kenaruzunlugu)
            turtle.right(360/self.kenarsayisi)    
    def __str__(self):
        return f"KenarSayisi:{self.kenarsayisi} KenarUzunluğu:{self.kenaruzunlugu}"
sekil1=Sekil(5,100,"red")
sekil1.ciz
turtle.done()#