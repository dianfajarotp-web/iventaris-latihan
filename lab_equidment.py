# models/lab_equipment.py

from assets import Asset


class LaboratoryEquipment(Asset):
    """
    Class LaboratoryEquipment merepresentasikan
    peralatan laboratorium seperti mikroskop,
    osiloskop, multimeter, dll.
    """

    def __init__(self, name, category, location,
                 equipment_type, brand=None, calibration_date=None):

        super().__init__(name, category, location)

        self.__equipment_type = equipment_type
        self.__brand = brand
        self.__calibration_date = calibration_date

    # =========================
    # GETTERS
    # =========================

    def get_equipment_type(self):
        return self.__equipment_type

    def get_brand(self):
        return self.__brand

    def get_calibration_date(self):
        return self.__calibration_date

    # =========================
    # SETTERS
    # =========================

    def set_equipment_type(self, equipment_type):

        if not equipment_type:
            raise ValueError("Jenis alat tidak boleh kosong")

        self.__equipment_type = equipment_type

    def set_brand(self, brand):
        self.__brand = brand

    def set_calibration_date(self, date):
        self.__calibration_date = date

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        info = self.basic_info()

        print("\n=== LAB EQUIPMENT ASSET ===")
        print(f"ID            : {info['id']}")
        print(f"Name          : {info['name']}")
        print(f"Category      : {info['category']}")
        print(f"Location      : {info['location']}")
        print(f"Condition     : {info['condition']}")
        print(f"Type          : {self.__equipment_type}")

        if self.__brand:
            print(f"Brand         : {self.__brand}")

        if self.__calibration_date:
            print(f"Calibration   : {self.__calibration_date}")

        print("===========================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"LabEquipment("
            f"name={self.get_name()}, "
            f"type={self.__equipment_type})"
        )