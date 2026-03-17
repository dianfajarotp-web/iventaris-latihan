# models/maintenance_record.py

from datetime import datetime


class MaintenanceRecord:
    """
    Class MaintenanceRecord digunakan untuk mencatat
    riwayat perawatan atau perbaikan asset.
    """

    def __init__(self, asset, description, technician):

        self.__asset = asset
        self.__description = description
        self.__technician = technician
        self.__date = datetime.now()

    # =========================
    # GETTERS
    # =========================

    def get_asset(self):
        return self.__asset

    def get_description(self):
        return self.__description

    def get_technician(self):
        return self.__technician

    def get_date(self):
        return self.__date

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        print("\n=== MAINTENANCE RECORD ===")
        print(f"Asset       : {self.__asset.get_name()}")
        print(f"Technician  : {self.__technician}")
        print(f"Description : {self.__description}")
        print(f"Date        : {self.__date.strftime('%Y-%m-%d %H:%M:%S')}")
        print("==========================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"MaintenanceRecord("
            f"asset={self.__asset.get_name()}, "
            f"technician={self.__technician})"
        )