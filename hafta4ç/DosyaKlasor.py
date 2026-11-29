import os
liste=os.listdir()
#print("Bulunduğun Klasor:",os.getcwd())
for a in liste:
    print(a,end="-")
    if os.path.isfile(a):
        print("Dosya",end="\n")
        print(a)
    else:
        print("<DIR>",end="\n")    