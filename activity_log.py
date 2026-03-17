# models/activity_log.py

from datetime import datetime


class ActivityLog:
    """
    Class ActivityLog digunakan untuk mencatat
    semua aktivitas pengguna dalam sistem.
    """

    def __init__(self, user, action, description):

        self.__user = user
        self.__action = action
        self.__description = description
        self.__timestamp = datetime.now()

    # =========================
    # GETTERS
    # =========================

    def get_user(self):
        return self.__user

    def get_action(self):
        return self.__action

    def get_description(self):
        return self.__description

    def get_timestamp(self):
        return self.__timestamp

    # =========================
    # DISPLAY METHOD
    # =========================

    def display_info(self):

        print("\n=== ACTIVITY LOG ===")
        print(f"User        : {self.__user.get_username()}")
        print(f"Role        : {self.__user.get_role()}")
        print(f"Action      : {self.__action}")
        print(f"Description : {self.__description}")
        print(f"Time        : {self.__timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        print("====================\n")

    # =========================
    # STRING REPRESENTATION
    # =========================

    def __str__(self):

        return (
            f"ActivityLog("
            f"user={self.__user.get_username()}, "
            f"action={self.__action})"
        )