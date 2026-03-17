# models/category.py

class Category:
    """
    Class Category digunakan untuk merepresentasikan
    kategori dari sebuah asset.
    Contoh kategori:
    - Computer
    - Furniture
    - Laboratory Equipment
    - Electronic Device
    """

    def __init__(self, name, description=""):
        self.__name = name
        self.__description = description

    # =========================
    # GETTERS
    # =========================

    def get_name(self):
        return self.__name

    def get_description(self):
        return self.__description

    # =========================
    # SETTERS
    # =========================

    def set_name(self, new_name):
        if not new_name:
            raise ValueError("Nama kategori tidak boleh kosong")

        self.__name = new_name

    def set_description(self, description):
        self.__description = description

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        print("Category Information")
        print("--------------------")
        print(f"Name        : {self.__name}")
        print(f"Description : {self.__description}")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):
        return self.__name

    def __repr__(self):
        return f"Category(name={self.__name})"