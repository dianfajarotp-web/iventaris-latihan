# models/asset.py

from abc import ABC, abstractmethod
from datetime import datetime
import uuid


class Asset(ABC):
    """
    Abstract base class untuk semua jenis asset.
    Semua asset kampus harus mewarisi class ini.
    """

    VALID_CONDITIONS = [
        "Good",
        "In Use",
        "Under Maintenance",
        "Broken",
        "Retired"
    ]

    def __init__(self, name, category, location):

        # encapsulated attributes
        self.__asset_id = str(uuid.uuid4())
        self.__name = name
        self.__category = category
        self.__location = location
        self.__condition = "Good"
        self.__created_at = datetime.now()

    # =========================
    # GETTERS
    # =========================

    def get_asset_id(self):
        return self.__asset_id

    def get_name(self):
        return self.__name

    def get_category(self):
        return self.__category

    def get_location(self):
        return self.__location

    def get_condition(self):
        return self.__condition

    def get_created_time(self):
        return self.__created_at

    # =========================
    # SETTERS
    # =========================

    def set_location(self, new_location):
        if not new_location:
            raise ValueError("Location tidak boleh kosong")

        self.__location = new_location

    def update_condition(self, new_condition):

        if new_condition not in Asset.VALID_CONDITIONS:
            raise ValueError(
                f"Condition harus salah satu dari {Asset.VALID_CONDITIONS}"
            )

        self.__condition = new_condition

    # =========================
    # UTILITY METHODS
    # =========================

    def basic_info(self):
        """
        Mengembalikan informasi dasar asset
        """

        return {
            "id": self.__asset_id,
            "name": self.__name,
            "category": str(self.__category),
            "location": str(self.__location),
            "condition": self.__condition,
            "created_at": self.__created_at.strftime("%Y-%m-%d %H:%M:%S")
        }

    # =========================
    # ABSTRACT METHOD
    # =========================

    @abstractmethod
    def display_info(self):
        """
        Harus diimplementasikan oleh child class
        """
        pass

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"Asset(ID={self.__asset_id}, "
            f"Name={self.__name}, "
            f"Condition={self.__condition})"
        )
    
    def to_dict(self):
        return {
            "id": self.get_id(),
            "name": self.get_name(),
            "category": self.get_category().get_name(),
            "location": self.get_location().get_room(),
            "type": self.__class__.__name__
    }