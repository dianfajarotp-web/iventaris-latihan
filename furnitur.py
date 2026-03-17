# models/furniture.py

from assets import Asset


class Furniture(Asset):
    """
    Class Furniture merepresentasikan asset furniture
    seperti meja, kursi, lemari, dan rak buku.
    """

    def __init__(self, name, category, location,
                 material, weight=None, color=None):

        super().__init__(name, category, location)

        self.__material = material
        self.__weight = weight
        self.__color = color

    # =========================
    # GETTERS
    # =========================

    def get_material(self):
        return self.__material

    def get_weight(self):
        return self.__weight

    def get_color(self):
        return self.__color

    # =========================
    # SETTERS
    # =========================

    def set_material(self, material):

        if not material:
            raise ValueError("Material tidak boleh kosong")

        self.__material = material

    def set_weight(self, weight):
        self.__weight = weight

    def set_color(self, color):
        self.__color = color

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        info = self.basic_info()

        print("\n=== FURNITURE ASSET ===")
        print(f"ID        : {info['id']}")
        print(f"Name      : {info['name']}")
        print(f"Category  : {info['category']}")
        print(f"Location  : {info['location']}")
        print(f"Condition : {info['condition']}")
        print(f"Material  : {self.__material}")

        if self.__weight:
            print(f"Weight    : {self.__weight}")

        if self.__color:
            print(f"Color     : {self.__color}")

        print("=======================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"Furniture("
            f"name={self.get_name()}, "
            f"material={self.__material})"
        )