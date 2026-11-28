pazar_kiyafet = ["Çorap","Atkı"]
lcw = ["Kaban","Pantolon"]
kahve = ["Beyazlatıcı","Çözünür kahve"]
pazar_yiyecek = ["Maydonoz","Patates"]

market = [kahve,"Bisküvi"]
kıyafet = [pazar_kiyafet, lcw]
alisverislistesi = [pazar_kiyafet, lcw, market]

#print(alisverislistesi)
#print(alisverislistesi[2])
#print(alisverislistesi[2][0])
#print(alisverislistesi[2][0][1])
alisverislistesi[2][0][1] = "Nescafe"
print(alisverislistesi)
#alisverislistesi[2][0].append("Şeker")
#kahve.append("Süt tozu")
#print(alisverislistesi)