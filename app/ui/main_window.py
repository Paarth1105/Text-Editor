from PySide6.QtWidgets import QMainWindow

from ui.text_area import TextArea
from ui.menu_bar import MenuBar
from ui.status_bar import StatusBar


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Python Text Editor")
        self.resize(900, 600)

        self.text_area = TextArea()
        self.menu_bar = MenuBar()
        self.status_bar = StatusBar()

        self.setMenuBar(self.menu_bar)
        self.setCentralWidget(self.text_area)
        self.setStatusBar(self.status_bar)