from computer import Computer
from furnitur import Furniture
from lab_equidment import LaboratoryEquipment
from electronic_device import ElectronicDevice
from category import Category
from location import Location


class AssetFactory:

    @staticmethod
    def create_asset(data):

        category = Category(data["category"])
        location = Location("Gedung", "1", data["location"])

        if data["type"] == "Computer":
            return Computer(data["name"], category, location, "i5", "8GB")

        elif data["type"] == "Furniture":
            return Furniture(data["name"], category, location, "Wood")

        elif data["type"] == "LaboratoryEquipment":
            return LaboratoryEquipment(data["name"], category, location, "Lab Tool")

        elif data["type"] == "ElectronicDevice":
            return ElectronicDevice(data["name"], category, location, "Device")

        else:
            raise ValueError("Tipe asset tidak dikenali")