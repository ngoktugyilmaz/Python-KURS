import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QTextEdit

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.label = QLabel("Fare ile bir şeyler yap.")
        self.setCentralWidget(self.label)

    def mouseMoveEvent(self, e):
        self.label.setText("hareket ediyor")

    def mousePressEvent(self, e):
        self.label.setText("Basıldı")

    def mouseReleaseEvent(self, e):
        self.label.setText("mouseReleaseEvent")

    def mouseDoubleClickEvent(self, e):
        self.label.setText("İki kez Basıldı")

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
