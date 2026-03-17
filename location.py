# models/location.py

class Location:
    """
    Class Location digunakan untuk menyimpan informasi
    lokasi fisik sebuah asset di dalam kampus.
    """

    def __init__(self, building, room, floor=None):
        self.__building = building
        self.__room = room
        self.__floor = floor

    # =========================
    # GETTERS
    # =========================

    def get_building(self):
        return self.__building

    def get_room(self):
        return self.__room

    def get_floor(self):
        return self.__floor

    # =========================
    # SETTERS
    # =========================

    def set_building(self, building):
        if not building:
            raise ValueError("Nama gedung tidak boleh kosong")

        self.__building = building

    def set_room(self, room):
        if not room:
            raise ValueError("Nama ruangan tidak boleh kosong")

        self.__room = room

    def set_floor(self, floor):
        self.__floor = floor

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        print("Location Information")
        print("--------------------")
        print(f"Building : {self.__building}")

        if self.__floor is not None:
            print(f"Floor    : {self.__floor}")

        print(f"Room     : {self.__room}")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        if self.__floor is not None:
            return f"{self.__building} - Floor {self.__floor} - {self.__room}"

        return f"{self.__building} - {self.__room}"

    def __repr__(self):

        return (
            f"Location(building={self.__building}, "
            f"room={self.__room}, "
            f"floor={self.__floor})"
        )