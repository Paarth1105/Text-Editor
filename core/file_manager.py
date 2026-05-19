class FileManager:

    @staticmethod
    def open_file(path):
        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    @staticmethod
    def save_file(path, text):
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)