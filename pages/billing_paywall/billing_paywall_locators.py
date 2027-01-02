from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class BillingPaywallLocators:
    app_package = Config().app_package

    IB_CLOSE_ID = f"{app_package}:id/ib_close"
    IV_BG_IMAGE_ID = f"{app_package}:id/iv_bg_image"
    IV_ICON_1_ID = f"{app_package}:id/iv_icon_1"
    IV_ICON_2_ID = f"{app_package}:id/iv_icon_2"
    IV_ICON_3_ID = f"{app_package}:id/iv_icon_3"
    IV_ICON_4_ID = f"{app_package}:id/iv_icon_4"
    LL_BOTTOM_ID = f"{app_package}:id/ll_bottom"
    LL_CONTENT_ID = f"{app_package}:id/ll_content"
    PROGRESS_BAR_ID = f"{app_package}:id/progressBar"
    TV_ACTION_ID = f"{app_package}:id/tv_action"
    TV_AUTO_RENEW_ID = f"{app_package}:id/tv_auto_renew"
    TV_DESCRIPTION_ID = f"{app_package}:id/tv_description"
    TV_TEXT_TITLE_ID = f"{app_package}:id/tv_text_title"
    VP_BG_IMAGES_ID = f"{app_package}:id/vp_bg_images"

    @staticmethod
    def ib_close():
        return AppiumBy.ID, BillingPaywallLocators.IB_CLOSE_ID

    @staticmethod
    def iv_bg_image():
        return AppiumBy.ID, BillingPaywallLocators.IV_BG_IMAGE_ID

    @staticmethod
    def iv_icon_1():
        return AppiumBy.ID, BillingPaywallLocators.IV_ICON_1_ID

    @staticmethod
    def iv_icon_2():
        return AppiumBy.ID, BillingPaywallLocators.IV_ICON_2_ID

    @staticmethod
    def iv_icon_3():
        return AppiumBy.ID, BillingPaywallLocators.IV_ICON_3_ID

    @staticmethod
    def iv_icon_4():
        return AppiumBy.ID, BillingPaywallLocators.IV_ICON_4_ID

    @staticmethod
    def ll_bottom():
        return AppiumBy.ID, BillingPaywallLocators.LL_BOTTOM_ID

    @staticmethod
    def ll_content():
        return AppiumBy.ID, BillingPaywallLocators.LL_CONTENT_ID

    @staticmethod
    def progress_bar():
        return AppiumBy.ID, BillingPaywallLocators.PROGRESS_BAR_ID

    @staticmethod
    def tv_action():
        return AppiumBy.ID, BillingPaywallLocators.TV_ACTION_ID

    @staticmethod
    def tv_auto_renew():
        return AppiumBy.ID, BillingPaywallLocators.TV_AUTO_RENEW_ID

    @staticmethod
    def tv_description():
        return AppiumBy.ID, BillingPaywallLocators.TV_DESCRIPTION_ID

    @staticmethod
    def tv_text_title():
        return AppiumBy.ID, BillingPaywallLocators.TV_TEXT_TITLE_ID

    @staticmethod
    def vp_bg_images():
        return AppiumBy.ID, BillingPaywallLocators.VP_BG_IMAGES_ID
