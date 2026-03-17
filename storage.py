# core/storage.py

import json
import os


class StorageManager:
    """
    Class untuk menyimpan dan membaca data dari file JSON.
    """

    def __init__(self, filepath):
        self.filepath = filepath

        # jika file belum ada → buat
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump([], f)

    # =========================
    # LOAD DATA
    # =========================

    def load_data(self):

        try:
            with open(self.filepath, "r") as f:
                return json.load(f)
        except:
            return []

    # =========================
    # SAVE DATA
    # =========================

    def save_data(self, data):

        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=4)

    # =========================
    # APPEND DATA
    # =========================

    def append_data(self, new_data):

        data = self.load_data()
        data.append(new_data)
        self.save_data(data)