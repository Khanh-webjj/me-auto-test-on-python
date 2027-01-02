from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class SharedLocators:
    app_package = Config().app_package

    IV_PREVIEW_ID = f"{app_package}:id/iv_preview"
    CV_CONTENT_ID = f"{app_package}:id/cv_content"
    IV_ICON_ID = f"{app_package}:id/iv_icon"
    TV_CANCEL_ID = f"{app_package}:id/tv_cancel"
    IV_IMAGE_AFTER_ID = f"{app_package}:id/iv_image_after"
    IV_IMAGE_BEFORE_ID = f"{app_package}:id/iv_image_before"
    BV_BOTTOM_BAR_ID = f"{app_package}:id/bv_bottom_bar"
    IV_AI_FILTER_ID = f"{app_package}:id/iv_ai_filter"
    IV_AI_GENERATE_ID = f"{app_package}:id/iv_ai_generate"
    IV_HOME_ID = f"{app_package}:id/iv_home"
    IV_MENU_ID = f"{app_package}:id/iv_menu"
    IV_PRO_ID = f"{app_package}:id/iv_pro"
    IV_TEMPLATE_ID = f"{app_package}:id/iv_template"
    LL_AI_FILTER_ID = f"{app_package}:id/ll_ai_filter"
    LL_AI_GENERATE_ID = f"{app_package}:id/ll_ai_generate"
    LL_BOTTOM_BAR_CONTENT_ID = f"{app_package}:id/ll_bottom_bar_content"
    LL_HOME_ID = f"{app_package}:id/ll_home"
    LL_TEMPLATE_ID = f"{app_package}:id/ll_template"
    LL_TOOLBAR_CONTENT_ID = f"{app_package}:id/ll_toolbar_content"
    LL_TOOLBAR_HEADER_ID = f"{app_package}:id/ll_toolbar_header"
    SV_FRAGMENT_ID = f"{app_package}:id/sv_fragment"
    TV_AI_FILTER_ID = f"{app_package}:id/tv_ai_filter"
    TV_AI_GENERATE_ID = f"{app_package}:id/tv_ai_generate"
    TV_APP_NAME_ID = f"{app_package}:id/tv_app_name"
    TV_HOME_ID = f"{app_package}:id/tv_home"
    TV_TEMPLATE_ID = f"{app_package}:id/tv_template"
    NAVIGATE_UP_ACCESSIBILITY_ID = "Navigate up"
    CV_FILTER_OUTLINE_ID = f"{app_package}:id/cv_filter_outline"
    SV_HOME_ID = f"{app_package}:id/sv_home"
    IV_FILTER_ID = f"{app_package}:id/iv_filter"
    IV_PRO_TAG_ID = f"{app_package}:id/iv_pro_tag"
    RV_FILTERS_ID = f"{app_package}:id/rv_filters"
    RV_TEMPLATE_ID = f"{app_package}:id/rv_template"
    RV_TEMPLATE_GROUPS_ID = f"{app_package}:id/rv_template_groups"
    VW_OVERLAY_ID = f"{app_package}:id/vw_overlay"
    TV_FILTER_AFTERNOON_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Afternoon']"
    TV_FILTER_GARDEN_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Garden']"
    TV_FILTER_LIBRARY_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Library']"
    TV_FILTER_MAPLE_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Maple']"
    TV_FILTER_SAKURA_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Sakura']"
    TV_FILTER_SNOW_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Snow']"
    TV_FILTER_STARRY_NIGHT_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_filter' and @text='Starry Night']"
    TV_SHOW_MORE_SEE_ALL_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_show_more' and @text='See All']"
    TEXTVIEW_VERSION_XPATH = "//android.widget.TextView[@text='Version']"

    @staticmethod
    def iv_preview():
        return AppiumBy.ID, SharedLocators.IV_PREVIEW_ID

    @staticmethod
    def cv_content():
        return AppiumBy.ID, SharedLocators.CV_CONTENT_ID

    @staticmethod
    def iv_icon():
        return AppiumBy.ID, SharedLocators.IV_ICON_ID

    @staticmethod
    def tv_cancel():
        return AppiumBy.ID, SharedLocators.TV_CANCEL_ID

    @staticmethod
    def iv_image_after():
        return AppiumBy.ID, SharedLocators.IV_IMAGE_AFTER_ID

    @staticmethod
    def iv_image_before():
        return AppiumBy.ID, SharedLocators.IV_IMAGE_BEFORE_ID

    @staticmethod
    def bv_bottom_bar():
        return AppiumBy.ID, SharedLocators.BV_BOTTOM_BAR_ID

    @staticmethod
    def iv_ai_filter():
        return AppiumBy.ID, SharedLocators.IV_AI_FILTER_ID

    @staticmethod
    def iv_ai_generate():
        return AppiumBy.ID, SharedLocators.IV_AI_GENERATE_ID

    @staticmethod
    def iv_home():
        return AppiumBy.ID, SharedLocators.IV_HOME_ID

    @staticmethod
    def iv_menu():
        return AppiumBy.ID, SharedLocators.IV_MENU_ID

    @staticmethod
    def iv_pro():
        return AppiumBy.ID, SharedLocators.IV_PRO_ID

    @staticmethod
    def iv_template():
        return AppiumBy.ID, SharedLocators.IV_TEMPLATE_ID

    @staticmethod
    def ll_ai_filter():
        return AppiumBy.ID, SharedLocators.LL_AI_FILTER_ID

    @staticmethod
    def ll_ai_generate():
        return AppiumBy.ID, SharedLocators.LL_AI_GENERATE_ID

    @staticmethod
    def ll_bottom_bar_content():
        return AppiumBy.ID, SharedLocators.LL_BOTTOM_BAR_CONTENT_ID

    @staticmethod
    def ll_home():
        return AppiumBy.ID, SharedLocators.LL_HOME_ID

    @staticmethod
    def ll_template():
        return AppiumBy.ID, SharedLocators.LL_TEMPLATE_ID

    @staticmethod
    def ll_toolbar_content():
        return AppiumBy.ID, SharedLocators.LL_TOOLBAR_CONTENT_ID

    @staticmethod
    def ll_toolbar_header():
        return AppiumBy.ID, SharedLocators.LL_TOOLBAR_HEADER_ID

    @staticmethod
    def sv_fragment():
        return AppiumBy.ID, SharedLocators.SV_FRAGMENT_ID

    @staticmethod
    def tv_ai_filter():
        return AppiumBy.ID, SharedLocators.TV_AI_FILTER_ID

    @staticmethod
    def tv_ai_generate():
        return AppiumBy.ID, SharedLocators.TV_AI_GENERATE_ID

    @staticmethod
    def tv_app_name():
        return AppiumBy.ID, SharedLocators.TV_APP_NAME_ID

    @staticmethod
    def tv_home():
        return AppiumBy.ID, SharedLocators.TV_HOME_ID

    @staticmethod
    def tv_template():
        return AppiumBy.ID, SharedLocators.TV_TEMPLATE_ID

    @staticmethod
    def navigate_up():
        return AppiumBy.ACCESSIBILITY_ID, SharedLocators.NAVIGATE_UP_ACCESSIBILITY_ID

    @staticmethod
    def cv_filter_outline():
        return AppiumBy.ID, SharedLocators.CV_FILTER_OUTLINE_ID

    @staticmethod
    def sv_home():
        return AppiumBy.ID, SharedLocators.SV_HOME_ID

    @staticmethod
    def iv_filter():
        return AppiumBy.ID, SharedLocators.IV_FILTER_ID

    @staticmethod
    def iv_pro_tag():
        return AppiumBy.ID, SharedLocators.IV_PRO_TAG_ID

    @staticmethod
    def rv_filters():
        return AppiumBy.ID, SharedLocators.RV_FILTERS_ID

    @staticmethod
    def rv_template():
        return AppiumBy.ID, SharedLocators.RV_TEMPLATE_ID

    @staticmethod
    def rv_template_groups():
        return AppiumBy.ID, SharedLocators.RV_TEMPLATE_GROUPS_ID

    @staticmethod
    def vw_overlay():
        return AppiumBy.ID, SharedLocators.VW_OVERLAY_ID

    @staticmethod
    def tv_filter_afternoon():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_AFTERNOON_XPATH

    @staticmethod
    def tv_filter_garden():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_GARDEN_XPATH

    @staticmethod
    def tv_filter_library():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_LIBRARY_XPATH

    @staticmethod
    def tv_filter_maple():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_MAPLE_XPATH

    @staticmethod
    def tv_filter_sakura():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_SAKURA_XPATH

    @staticmethod
    def tv_filter_snow():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_SNOW_XPATH

    @staticmethod
    def tv_filter_starry_night():
        return AppiumBy.XPATH, SharedLocators.TV_FILTER_STARRY_NIGHT_XPATH

    @staticmethod
    def tv_show_more_see_all():
        return AppiumBy.XPATH, SharedLocators.TV_SHOW_MORE_SEE_ALL_XPATH

    @staticmethod
    def textview_version():
        return AppiumBy.XPATH, SharedLocators.TEXTVIEW_VERSION_XPATH
