# models/computer.py

from assets import Asset


class Computer(Asset):
    """
    Class Computer merepresentasikan asset komputer
    yang ada di kampus seperti komputer laboratorium
    atau komputer staff.
    """

    def __init__(self, name, category, location,
                 processor, ram, storage, gpu=None):

        super().__init__(name, category, location)

        self.__processor = processor
        self.__ram = ram
        self.__storage = storage
        self.__gpu = gpu

    # =========================
    # GETTERS
    # =========================

    def get_processor(self):
        return self.__processor

    def get_ram(self):
        return self.__ram

    def get_storage(self):
        return self.__storage

    def get_gpu(self):
        return self.__gpu

    # =========================
    # SETTERS
    # =========================

    def set_processor(self, processor):

        if not processor:
            raise ValueError("Processor tidak boleh kosong")

        self.__processor = processor

    def set_ram(self, ram):

        if not ram:
            raise ValueError("RAM tidak boleh kosong")

        self.__ram = ram

    def set_storage(self, storage):

        if not storage:
            raise ValueError("Storage tidak boleh kosong")

        self.__storage = storage

    def set_gpu(self, gpu):
        self.__gpu = gpu

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        info = self.basic_info()

        print("\n=== COMPUTER ASSET ===")
        print(f"ID        : {info['id']}")
        print(f"Name      : {info['name']}")
        print(f"Category  : {info['category']}")
        print(f"Location  : {info['location']}")
        print(f"Condition : {info['condition']}")
        print(f"Processor : {self.__processor}")
        print(f"RAM       : {self.__ram}")
        print(f"Storage   : {self.__storage}")

        if self.__gpu:
            print(f"GPU       : {self.__gpu}")

        print("======================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"Computer("
            f"name={self.get_name()}, "
            f"processor={self.__processor}, "
            f"ram={self.__ram})"
        )