ilan1 = {"adi":"acil satılık ev","fiyatı":5000000}
ilan2 = {"adi":"öğretmenden satılık cilo","fiyatı":300000}
ilan3 = {"adi":"Sıfır ayarında tablet","fiyatı":10000}
ilan4 = {"adi":"Bayandan temiz araç","fiyatı":1000000}
ilanlar = {"254" : ilan1,"568" : ilan2,"587" : ilan3,}

#print(ilanlar,"\n"*2)
#print(*ilanlar.values(),sep="\n")

ilanlar.update({"222":ilan4})
print(*ilanlar.values(),sep="\n")