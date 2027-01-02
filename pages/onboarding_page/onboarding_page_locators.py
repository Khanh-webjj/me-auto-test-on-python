from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class OnboardingPageLocators:
    app_package = Config().app_package

    ROOT_ID = f"{app_package}:id/root"
    CONTINUE_BUTTON_ID = f"{app_package}:id/tv_onboard_continue"
    FEATURE_TITLE_ID = f"{app_package}:id/tv_feature_title"
    FEATURE_DESCRIPTION_ID = f"{app_package}:id/tv_feature_desc"
    BEFORE_LABEL_ID = f"{app_package}:id/tv_before"
    AFTER_LABEL_ID = f"{app_package}:id/tv_after"
    IMAGE_BEFORE_ID = f"{app_package}:id/iv_image_before"
    IMAGE_AFTER_ID = f"{app_package}:id/iv_image_after"
    IMAGE_SLIDER_ID = f"{app_package}:id/fl_image_slider"
    SLIDER_DIVIDER_ID = f"{app_package}:id/cl_divider"
    HANDLE_SLIDER_ID = f"{app_package}:id/iv_hand_slider"
    PREVIEW_VIEWPAGER_ID = f"{app_package}:id/vp_preview_images"
    FEATURE_TEXT_BOX_ID = f"{app_package}:id/bv_text_box"
    BOTTOM_CARD_ID = f"{app_package}:id/ll_bottom_card"

    @staticmethod
    def root():
        return AppiumBy.ID, OnboardingPageLocators.ROOT_ID

    @staticmethod
    def continue_button():
        return AppiumBy.ID, OnboardingPageLocators.CONTINUE_BUTTON_ID

    @staticmethod
    def feature_title():
        return AppiumBy.ID, OnboardingPageLocators.FEATURE_TITLE_ID

    @staticmethod
    def feature_description():
        return AppiumBy.ID, OnboardingPageLocators.FEATURE_DESCRIPTION_ID

    @staticmethod
    def before_label():
        return AppiumBy.ID, OnboardingPageLocators.BEFORE_LABEL_ID

    @staticmethod
    def after_label():
        return AppiumBy.ID, OnboardingPageLocators.AFTER_LABEL_ID

    @staticmethod
    def image_before():
        return AppiumBy.ID, OnboardingPageLocators.IMAGE_BEFORE_ID

    @staticmethod
    def image_after():
        return AppiumBy.ID, OnboardingPageLocators.IMAGE_AFTER_ID

    @staticmethod
    def image_slider():
        return AppiumBy.ID, OnboardingPageLocators.IMAGE_SLIDER_ID

    @staticmethod
    def slider_divider():
        return AppiumBy.ID, OnboardingPageLocators.SLIDER_DIVIDER_ID

    @staticmethod
    def handle_slider():
        return AppiumBy.ID, OnboardingPageLocators.HANDLE_SLIDER_ID

    @staticmethod
    def preview_viewpager():
        return AppiumBy.ID, OnboardingPageLocators.PREVIEW_VIEWPAGER_ID

    @staticmethod
    def feature_text_box():
        return AppiumBy.ID, OnboardingPageLocators.FEATURE_TEXT_BOX_ID

    @staticmethod
    def bottom_card():
        return AppiumBy.ID, OnboardingPageLocators.BOTTOM_CARD_ID
