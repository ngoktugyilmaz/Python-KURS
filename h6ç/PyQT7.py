import sys
from PyQt6.QtWidgets import *
app=QApplication(sys.argv)
window=QMainWindow()
window.setWindowTitle("Voleybol Giriş Uygulaması")
window.setFixedWidth(500)
window.setFixedHeight(400)
layout=QVBoxLayout()
layout.addWidget(QLabel("Kullanıcı Adı:"))
kutukulad=QLineEdit()
layout.addWidget(kutukulad)
layout.addWidget(QLabel("Şifre:"))
kutusifre=QLineEdit()
layout.addWidget(kutusifre)
dugme1=QPushButton("Giriş Yap")
layout.addWidget(dugme1)
bilgi=QLabel("aaaa")
layout.addWidget(bilgi)
widget = QWidget()
widget.setLayout(layout)
window.setCentralWidget(widget)

def kontrol():
    
    kad=kutukulad.text()
    sifre=kutusifre.text()
    if kad=="a"and sifre=="111":
        bilgi.setText("Giriş Başarılı")
        
    else:
        bilgi.setText("Giriş Başarısız")

dugme1.clicked.connect(kontrol)
window.show()

app.exec()

