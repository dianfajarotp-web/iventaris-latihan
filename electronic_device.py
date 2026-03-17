# models/electronic_device.py

from assets import Asset


class ElectronicDevice(Asset):
    """
    Class ElectronicDevice merepresentasikan perangkat elektronik
    seperti proyektor, printer, AC, speaker, dll.
    """

    def __init__(self, name, category, location,
                 device_type, brand=None, power=None):

        super().__init__(name, category, location)

        self.__device_type = device_type
        self.__brand = brand
        self.__power = power

    # =========================
    # GETTERS
    # =========================

    def get_device_type(self):
        return self.__device_type

    def get_brand(self):
        return self.__brand

    def get_power(self):
        return self.__power

    # =========================
    # SETTERS
    # =========================

    def set_device_type(self, device_type):

        if not device_type:
            raise ValueError("Jenis perangkat tidak boleh kosong")

        self.__device_type = device_type

    def set_brand(self, brand):
        self.__brand = brand

    def set_power(self, power):
        self.__power = power

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        info = self.basic_info()

        print("\n=== ELECTRONIC DEVICE ===")
        print(f"ID        : {info['id']}")
        print(f"Name      : {info['name']}")
        print(f"Category  : {info['category']}")
        print(f"Location  : {info['location']}")
        print(f"Condition : {info['condition']}")
        print(f"Type      : {self.__device_type}")

        if self.__brand:
            print(f"Brand     : {self.__brand}")

        if self.__power:
            print(f"Power     : {self.__power}")

        print("=========================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"ElectronicDevice("
            f"name={self.get_name()}, "
            f"type={self.__device_type})"
        )