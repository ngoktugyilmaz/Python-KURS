import turtle as t, random as r
class Oyuncu:
    def __init__(self, ad, can=100):
        self.adi = ad
        self.cani = can

class Terorist(Oyuncu):
    def __init__(self, ad, can=50):
        super().__init__(ad, can)
    # def oyuncu_olustur(self):
        t.up()
        x = r.randint(-300,0)
        y = r.randint(-300,300)
        t.goto(x,y)
        t.down()
        for a in range(3):
            t.forward(100)
            t.right(120)

class Polis(Oyuncu):
    def __init__(self, ad, can=100):
        super().__init__(ad, can)
    # def oyuncu_olustur(self):
        t.up()
        x = r.randint(0,300)
        y = r.randint(-300,300)
        t.goto(x,y)
        t.down()
        for a in range(4):
            t.forward(100)
            t.right(90)
        t.write(f"{self.adi}-{self.cani}", align="center", font=("Arial", 16, "bold"))

oyuncu1 = Terorist("Efe23", 80)
oyuncu3 = Terorist("Dinox")
oyuncu4 = Terorist("Ankarali")
# oyuncu2 = Terorist("Efe23", 80)
oyuncu2 = Polis("Ege12", 90)
# oyuncu2.oyuncu_olustur()
oyuncu5 = Polis("Adil")
oyuncu6 = Polis("XXX___")

t.done()