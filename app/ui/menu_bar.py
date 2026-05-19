from PySide6.QtWidgets import QMenuBar


class MenuBar(QMenuBar):

    def __init__(self):
        super().__init__()

        self.file_menu = self.addMenu("File")

        self.new_action = self.file_menu.addAction("New")
        self.open_action = self.file_menu.addAction("Open")
        self.save_action = self.file_menu.addAction("Save")
        self.save_as_action = self.file_menu.addAction("Save As")
        self.exit_action = self.file_menu.addAction("Exit")