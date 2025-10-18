from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton


class StartButton(QPushButton):
    def __init__(self):
        super().__init__()
        self.setText("Start")


class WelcomeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Antivirus")
        self.setGeometry(1000, 1000, 800, 600)
        self.startButton = StartButton()
        self.startButton.setGeometry(300, 400, 400, 200)
