import json
import os

class Settings:

    def __init__(self):
        self.config_path = "editor_settings.json"
        self.data = {
            "theme": "light",
            "font_size": 12
        }

    def load(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, "r") as f:
                self.data = json.load(f)

    def save(self):
        with open(self.config_path, "w") as f:
            json.dump(self.data, f, indent=4)

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value