from PyQt6.QtWidgets import *

app = QApplication([])
button = QPushButton('Giriş Yap')

def on_button_clicked():
    GirisS = QApplication([])
    GirisP=QWidget()
    KullaniciA=QMessageBox
    KullaniciA.setText("Kullanıcı Adınızı Giriniz")
    GirisS.exec()
    GirisP.show()

button.clicked.connect(on_button_clicked)
button.show()
app.exec()
