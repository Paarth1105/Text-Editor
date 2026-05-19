class Document:
    def __init__(self):
        self.text = ""
        self.file_path = None
        self.modified = False

    def set_text(self, text: str):
        self.text = text
        self.modified = True

    def get_text(self):
        return self.text

    def set_file_path(self, path: str):
        self.file_path = path

    def mark_saved(self):
        self.modified = False

    def is_modified(self):
        return self.modified