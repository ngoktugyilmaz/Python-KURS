import sys
import secrets
import string

from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QDesktopServices, QGuiApplication
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QComboBox, QPushButton, QTextEdit
)

PLATFORMLAR = {
    "Instagram": "https://www.instagram.com/accounts/emailsignup/",
    "X": "https://x.com/i/flow/signup",
    "YouTube": "https://accounts.google.com/signup",  # YouTube, Google hesabı kullanır
    "Wplace": "https://wplace.live",
}

MAIL_KAYIT = "https://account.proton.me/signup"


def sifre_uret(uzunluk=16):
    karakterler = string.ascii_letters + string.digits + "!@#$%&*?"
    while True:
        s = "".join(secrets.choice(karakterler) for _ in range(uzunluk))
        if (any(c.islower() for c in s) and any(c.isupper() for c in s)
                and any(c.isdigit() for c in s) and any(c in "!@#$%&*?" for c in s)):
            return s


KELIMELER = [
    "mavi", "kartal", "bulut", "yildiz", "deniz", "orman", "ruzgar", "kaplan",
    "gunes", "dag", "nehir", "sahin", "aslan", "toprak", "ates", "kuzey",
]


def kullanici_adi_uret(platform=None):
    # Basit, kısa, sadece harf ve rakam: örn. mavikartal4827
    kelime1 = secrets.choice(KELIMELER)
    kelime2 = secrets.choice(KELIMELER)
    rakam = "".join(secrets.choice(string.digits) for _ in range(4))
    return f"{kelime1}{kelime2}{rakam}"


class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hesap Yardımcısı")
        self.resize(460, 420)

        ana = QVBoxLayout(self)
        ana.addWidget(QLabel("Platform seç:"))

        self.menu = QComboBox()
        self.menu.addItems(PLATFORMLAR.keys())
        ana.addWidget(self.menu)

        self.btn_uret = QPushButton("Bilgileri Üret")
        self.btn_uret.clicked.connect(self.bilgileri_uret)
        ana.addWidget(self.btn_uret)

        self.cikti = QTextEdit()
        self.cikti.setReadOnly(True)
        ana.addWidget(self.cikti)

        alt = QHBoxLayout()
        self.btn_mail = QPushButton("Mail Kayıt Sayfasını Aç")
        self.btn_mail.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(MAIL_KAYIT)))
        self.btn_site = QPushButton("Platform Kayıt Sayfasını Aç")
        self.btn_site.clicked.connect(self.siteyi_ac)
        self.btn_kopyala = QPushButton("Kopyala")
        self.btn_kopyala.clicked.connect(self.kopyala)
        for b in (self.btn_mail, self.btn_site, self.btn_kopyala):
            alt.addWidget(b)
        ana.addLayout(alt)

    def bilgileri_uret(self):
        platform = self.menu.currentText()
        kadi = kullanici_adi_uret(platform)
        sifre = sifre_uret()
        # Mail adresi önerisi: gerçek hesap, mail sağlayıcıda siz oluşturana kadar yoktur
        mail_onerisi = f"{kadi}@proton.me"
        self.cikti.setPlainText(
            f"Platform      : {platform}\n"
            f"Kullanıcı adı : {kadi}\n"
            f"Mail önerisi  : {mail_onerisi}\n"
            f"Şifre         : {sifre}\n\n"
            f"Adımlar:\n"
            f"1) 'Mail Kayıt Sayfasını Aç' ile mail hesabını oluştur.\n"
            f"2) 'Platform Kayıt Sayfasını Aç' ile {platform} kaydını tamamla.\n"
            f"3) Doğrulama adımlarını (kod/CAPTCHA) kendin gir."
        )

    def siteyi_ac(self):
        QDesktopServices.openUrl(QUrl(PLATFORMLAR[self.menu.currentText()]))

    def kopyala(self):
        QGuiApplication.clipboard().setText(self.cikti.toPlainText())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Pencere()
    w.show()
    sys.exit(app.exec())