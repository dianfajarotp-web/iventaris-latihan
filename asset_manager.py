from storage import StorageManager
from factory import AssetFactory
from loggable import LoggableMixin
from validation import ValidationMixin


class AssetManager(LoggableMixin, ValidationMixin):

    def __init__(self):
        super().__init__()

        self.__assets = []
        self.storage = StorageManager("data/assets.json")

        self.load_assets()

    # =========================
    # LOAD & SAVE
    # =========================

    def load_assets(self):

        data = self.storage.load_data()

        for item in data:
            asset = AssetFactory.create_asset(item)
            self.__assets.append(asset)

    def save_assets(self):

        data = [asset.to_dict() for asset in self.__assets]
        self.storage.save_data(data)

    # =========================
    # ASSET
    # =========================

    def add_asset(self, asset, user):

        self.__assets.append(asset)
        self.save_assets()

        self.log_activity(user, "ADD_ASSET", asset.get_name())

    def show_all_assets(self):

        for asset in self.__assets:
            asset.display_info()