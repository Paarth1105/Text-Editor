from PySide6.QtWidgets import QTextEdit


class TextArea(QTextEdit):

    def __init__(self):
        super().__init__()
        self.setPlaceholderText("Start typing...")