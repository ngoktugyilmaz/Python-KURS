"""ilk designer kullanımı"""
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication

app = QApplication([])
pencere = uic.loadUi("h6ç/deneme.ui")# UI dosyasını yükle

def tiklandi(): # Butona basılınca çalışacak fonksiyon
    print("Butona tiklandi")

pencere.Dugme1.clicked.connect(tiklandi) # Buton bağlantısı

pencere.show()# Pencereyi göster
app.exec()
# app.exec_() programı çalıştırır ama çıkış kontrolü zayıf
# sys.exit(app.exec_()) programı düzgün kapatır. Büyük projelerde, Hata yönetiminde, Script’lerin doğru sonlanmasında daha temiz ve doğru kapanış
