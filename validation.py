# mixins/validation.py

class ValidationMixin:
    """
    Mixin untuk validasi input data.
    """

    def validate_not_empty(self, value, field_name):
        """
        Validasi agar value tidak kosong.
        """

        if value is None or value == "":
            raise ValueError(f"{field_name} tidak boleh kosong")

        return value

    def validate_string(self, value, field_name):
        """
        Validasi agar value berupa string.
        """

        if not isinstance(value, str):
            raise TypeError(f"{field_name} harus berupa string")

        return value

    def validate_number(self, value, field_name):
        """
        Validasi agar value berupa angka.
        """

        if not isinstance(value, (int, float)):
            raise TypeError(f"{field_name} harus berupa angka")

        return value

    def validate_choice(self, value, choices, field_name):
        """
        Validasi agar value termasuk dalam pilihan tertentu.
        """

        if value not in choices:
            raise ValueError(
                f"{field_name} harus salah satu dari {choices}"
            )

        return value