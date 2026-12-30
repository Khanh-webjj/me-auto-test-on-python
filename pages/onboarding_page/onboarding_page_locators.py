
from appium.webdriver.common.appiumby import AppiumBy
from core.util.config import Config


class OnboardingPageLocators:
    app_package = Config().app_package

    # Root
    __ROOT_ID__ = f"{app_package}:id/root"

    # Main action
    __CONTINUE_BUTTON_ID__ = f"{app_package}:id/tv_onboard_continue"

    # Feature information
    __FEATURE_TITLE_ID__ = f"{app_package}:id/tv_feature_title"
    __FEATURE_DESCRIPTION_ID__ = f"{app_package}:id/tv_feature_desc"

    # Before / After labels
    __BEFORE_LABEL_ID__ = f"{app_package}:id/tv_before"
    __AFTER_LABEL_ID__ = f"{app_package}:id/tv_after"

    # Before / After images
    __IMAGE_BEFORE_ID__ = f"{app_package}:id/iv_image_before"
    __IMAGE_AFTER_ID__ = f"{app_package}:id/iv_image_after"

    # Image comparison
    __IMAGE_SLIDER_ID__ = f"{app_package}:id/fl_image_slider"
    __SLIDER_DIVIDER_ID__ = f"{app_package}:id/cl_divider"
    __HANDLE_SLIDER_ID__ = f"{app_package}:id/iv_hand_slider"

    # Preview container
    __PREVIEW_VIEWPAGER_ID__ = f"{app_package}:id/vp_preview_images"

    # Feature text container
    __FEATURE_TEXT_BOX_ID__ = f"{app_package}:id/bv_text_box"
    __BOTTOM_CARD_ID__ = f"{app_package}:id/ll_bottom_card"

    # Root locator
    @staticmethod
    def root():
        return AppiumBy.ID, OnboardingPageLocators.__ROOT_ID__

    # Main action
    @staticmethod
    def continue_button():
        return AppiumBy.ID, OnboardingPageLocators.__CONTINUE_BUTTON_ID__

    # Feature information
    @staticmethod
    def feature_title():
        return AppiumBy.ID, OnboardingPageLocators.__FEATURE_TITLE_ID__

    @staticmethod
    def feature_description():
        return AppiumBy.ID, OnboardingPageLocators.__FEATURE_DESCRIPTION_ID__

    # Before / After labels
    @staticmethod
    def before_label():
        return AppiumBy.ID, OnboardingPageLocators.__BEFORE_LABEL_ID__

    @staticmethod
    def after_label():
        return AppiumBy.ID, OnboardingPageLocators.__AFTER_LABEL_ID__

    # Before / After images
    @staticmethod
    def image_before():
        return AppiumBy.ID, OnboardingPageLocators.__IMAGE_BEFORE_ID__

    @staticmethod
    def image_after():
        return AppiumBy.ID, OnboardingPageLocators.__IMAGE_AFTER_ID__

    # Image comparison
    @staticmethod
    def image_slider():
        return AppiumBy.ID, OnboardingPageLocators.__IMAGE_SLIDER_ID__

    @staticmethod
    def slider_divider():
        return AppiumBy.ID, OnboardingPageLocators.__SLIDER_DIVIDER_ID__

    @staticmethod
    def handle_slider():
        return AppiumBy.ID, OnboardingPageLocators.__HANDLE_SLIDER_ID__

    # Preview container
    @staticmethod
    def preview_viewpager():
        return AppiumBy.ID, OnboardingPageLocators.__PREVIEW_VIEWPAGER_ID__

    # Feature text container
    @staticmethod
    def feature_text_box():
        return AppiumBy.ID, OnboardingPageLocators.__FEATURE_TEXT_BOX_ID__

    @staticmethod
    def bottom_card():
        return AppiumBy.ID, OnboardingPageLocators.__BOTTOM_CARD_ID__
