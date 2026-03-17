from asset_manager import AssetManager
from auth import AuthSystem
from category import Category
from location import Location
from computer import Computer


def main():

    auth = AuthSystem()
    manager = AssetManager()

    user_data = None

    while not user_data:
        user_data = auth.login()

    while True:

        print("\n=== ASSETRA V3 ===")
        print("1. Tambah Asset")
        print("2. Lihat Asset")
        print("3. Maintenance")
        print("4. Dashboard")
        print("5. Log")
        print("6. Keluar")

        choice = input("Pilih: ")

        try:

            if choice == "1":

                name = input("Nama: ")
                cat = Category(input("Kategori: "))
                loc = Location("Gedung A", "1", "Lab")

                asset = Computer(name, cat, loc, "i5", "8GB")

                manager.add_asset(asset, user_data)
                print("Berhasil!")

            elif choice == "2":
                manager.show_all_assets()

            elif choice == "3":
                manager.add_maintenance(
                    input("ID: "),
                    input("Deskripsi: "),
                    input("Teknisi: "),
                    user_data
                )

            elif choice == "4":
                manager.dashboard()

            elif choice == "5":
                manager.show_logs()

            elif choice == "6":
                break

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()