from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class ProFeatureDialogLocators:
    app_package = Config().app_package

    BUTTON1_WATCH_ADS_ID = "android:id/button1"
    BUTTON2_CANCEL_ID = "android:id/button2"
    MESSAGE_ID = "android:id/message"
    ALERT_TITLE_ID = f"{app_package}:id/alertTitle"

    @staticmethod
    def button1_watch_ads():
        return AppiumBy.ID, ProFeatureDialogLocators.BUTTON1_WATCH_ADS_ID

    @staticmethod
    def button2_cancel():
        return AppiumBy.ID, ProFeatureDialogLocators.BUTTON2_CANCEL_ID

    @staticmethod
    def message():
        return AppiumBy.ID, ProFeatureDialogLocators.MESSAGE_ID

    @staticmethod
    def alert_title():
        return AppiumBy.ID, ProFeatureDialogLocators.ALERT_TITLE_ID
