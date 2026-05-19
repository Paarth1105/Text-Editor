from PySide6.QtWidgets import QFileDialog

from core.document import Document
from core.file_manager import FileManager


class AppController:

    def __init__(self, window):

        self.window = window
        self.document = Document()

        self.connect_actions()
        self.connect_text_change()

    def connect_actions(self):

        menu = self.window.menu_bar

        menu.open_action.triggered.connect(self.open_file)
        menu.save_action.triggered.connect(self.save_file)
        menu.save_as_action.triggered.connect(self.save_file_as)
        menu.new_action.triggered.connect(self.new_file)
        menu.exit_action.triggered.connect(self.window.close)

    def connect_text_change(self):

        self.window.text_area.textChanged.connect(self.text_modified)

    def text_modified(self):

        text = self.window.text_area.toPlainText()
        self.document.set_text(text)

    def new_file(self):

        self.window.text_area.clear()
        self.document = Document()

    def open_file(self):

        path, _ = QFileDialog.getOpenFileName(
            self.window,
            "Open File",
            "",
            "Text Files (*.txt);;All Files (*)"
        )

        if path:
            text = FileManager.open_file(path)

            self.window.text_area.setPlainText(text)
            self.document.set_text(text)
            self.document.set_file_path(path)

            self.window.status_bar.showMessage(f"Opened {path}")

    def save_file(self):

        if self.document.file_path:
            text = self.window.text_area.toPlainText()

            FileManager.save_file(self.document.file_path, text)
            self.document.mark_saved()

            self.window.status_bar.showMessage("File saved")

        else:
            self.save_file_as()

    def save_file_as(self):

        path, _ = QFileDialog.getSaveFileName(
            self.window,
            "Save File",
            "",
            "Text Files (*.txt);;All Files (*)"
        )

        if path:
            text = self.window.text_area.toPlainText()

            FileManager.save_file(path, text)
            self.document.set_file_path(path)
            self.document.mark_saved()

            self.window.status_bar.showMessage("File saved")