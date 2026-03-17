# utils/auth.py

class AuthSystem:
    """
    Sistem login sederhana berbasis username & role
    """

    def __init__(self):
        self.__users = [
            {"username": "admin", "role": "admin"},
            {"username": "tech", "role": "technician"},
            {"username": "staff", "role": "staff"}
        ]

    def login(self):

        username = input("Username: ")

        for user in self.__users:
            if user["username"] == username:
                print(f"Login berhasil sebagai {user['role']}")
                return user

        print("User tidak ditemukan!")
        return None