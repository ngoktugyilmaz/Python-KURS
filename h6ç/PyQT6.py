# Pencere sınıfı ile farklı nesneler oluştma
from PyQt6.QtWidgets import *

class AnaPencere(QMainWindow):
    def __init__(self, baslik,dugmeler = ["Cari", "Stok"]):
        super().__init__()

        self.setWindowTitle(baslik)
        self.setFixedSize(300,200)
        icerik = QVBoxLayout()
        buton1 = QPushButton('Tıkla')
        icerik.addWidget(buton1)
        for a in dugmeler:
            icerik.addWidget(QPushButton(a))

        icerik.addWidget(QLabel('Bilgi'))
        def tiklandi():
            icerik.addWidget(QPushButton('tikladin'))
            bilgi = QMessageBox()
            bilgi.setText('Tıkladın!')
            bilgi.exec()

        buton1.clicked.connect(tiklandi)
        eleman = QWidget()
        eleman.setLayout(icerik)

        self.setCentralWidget(eleman)

app = QApplication([])
pencere1 = AnaPencere("Pencere1")
pencere2 = AnaPencere("Pencerex",["Veli","Öğrenci","Yönetici"])
pencere1.show()
pencere2.show()
app.exec()