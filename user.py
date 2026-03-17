# models/user.py

class User:
    """
    Class User merepresentasikan pengguna sistem.
    Bisa berupa Admin, Technician, atau Staff.
    """

    def __init__(self, username, role):

        self.__username = username
        self.__role = role

    # =========================
    # GETTERS
    # =========================

    def get_username(self):
        return self.__username

    def get_role(self):
        return self.__role

    # =========================
    # SETTERS
    # =========================

    def set_username(self, username):

        if not username:
            raise ValueError("Username tidak boleh kosong")

        self.__username = username

    def set_role(self, role):

        valid_roles = ["admin", "technician", "staff"]

        if role.lower() not in valid_roles:
            raise ValueError("Role tidak valid")

        self.__role = role.lower()

    # =========================
    # ROLE CHECK METHODS
    # =========================

    def is_admin(self):
        return self.__role == "admin"

    def is_technician(self):
        return self.__role == "technician"

    def is_staff(self):
        return self.__role == "staff"

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        print("\n=== USER INFO ===")
        print(f"Username : {self.__username}")
        print(f"Role     : {self.__role}")
        print("=================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return f"User(username={self.__username}, role={self.__role})"