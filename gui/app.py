import sys
from PySide6.QtWidgets import QApplication
from gui.m_win import MainWindow

def run():
    print('yh')
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

