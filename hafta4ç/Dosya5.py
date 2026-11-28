d = open("hafta4ç/rehber.dat","r",encoding="utf8")
okunan = d.readlines()
print(okunan)
print("Adı Soyadı\tTelefonu")
print("═══════════════════════════")
for kayit in okunan:
    temizk = kayit.strip() 
    parcalis = temizk.split("-")
    print(parcalis[0],"\t",parcalis[1])