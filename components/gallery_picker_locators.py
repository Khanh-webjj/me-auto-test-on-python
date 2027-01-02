from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class GalleryPickerLocators:
    app_package = Config().app_package

    IV_ARROW_ID = f"{app_package}:id/iv_arrow"
    IV_GALLERY_ITEM_ID = f"{app_package}:id/iv_gallery_item"
    RV_GALLERY_ID = f"{app_package}:id/rv_gallery"
    TV_ALBUM_ID = f"{app_package}:id/tv_album"

    @staticmethod
    def iv_arrow():
        return AppiumBy.ID, GalleryPickerLocators.IV_ARROW_ID

    @staticmethod
    def iv_gallery_item():
        return AppiumBy.ID, GalleryPickerLocators.IV_GALLERY_ITEM_ID

    @staticmethod
    def rv_gallery():
        return AppiumBy.ID, GalleryPickerLocators.RV_GALLERY_ID

    @staticmethod
    def tv_album():
        return AppiumBy.ID, GalleryPickerLocators.TV_ALBUM_ID
