# mixins/loggable.py

from activity_log import ActivityLog


class LoggableMixin:
    """
    Mixin untuk menambahkan fitur logging
    ke dalam class lain.
    """

    def __init__(self):
        self._logs = []

    def log_activity(self, user, action, description):
        """
        Menambahkan aktivitas ke log.
        """

        log = ActivityLog(user, action, description)
        self._logs.append(log)

    def get_logs(self):
        """
        Mengembalikan semua log aktivitas.
        """
        return self._logs

    def show_logs(self):
        """
        Menampilkan semua log.
        """

        if not self._logs:
            print("\nTidak ada aktivitas.\n")
            return

        print("\n=== SYSTEM LOGS ===")
        for log in self._logs:
            log.display_info()
        print("===================\n")