from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class HomePageLocators:
    app_package = Config().app_package

    ROOT_ID = f"{app_package}:id/sv_fragment"
    MENU_BUTTON_ID = f"{app_package}:id/iv_menu"
    PRO_BUTTON_ID = f"{app_package}:id/iv_pro"
    COVER_ID = f"{app_package}:id/iv_image_before"
    COVER_TITLE_ID = f"{app_package}:id/tv_top_title"
    TRY_NOW_BUTTON_ID = f"{app_package}:id/tv_try_now"
    REMOVE_OBJECTS_BUTTON_ID = f"{app_package}:id/btn_primary_remove"
    REMOVE_BACKGROUND_BUTTON_ID = f"{app_package}:id/btn_primary_background"
    START_EDITING_BUTTON_ID = f"{app_package}:id/btn_start_editing"
    SECONDARY_ACTIONS_SCROLLVIEW_ID = f"{app_package}:id/rv_secondary_actions"
    AI_ENHANCE_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="AI Enhance"]'
    AI_REPLACE_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="AI Replace"]'
    COLLAGE_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Collage"]'
    DESIGN_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Design"]'
    FILTER_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Filter"]'
    BLUR_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Blur"]'
    BRUSHES_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Brushes"]'
    CROP_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Crop"]'
    STICKER_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Sticker"]'
    AI_FILTERS_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="AI Filters"]'
    AI_EXPAND_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="AI Expand"]'
    AI_GENERATE_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="AI Generate"]'
    FRAME_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Frame"]'
    ADJUST_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Adjust"]'
    TEXTURE_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Texture"]'
    RESHAPE_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Reshape"]'
    TEXT_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Text"]'
    BASIC_EDIT_BUTTON_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_secondary_title" and @text="Basic Edit"]'
    REMOVE_BACKGROUND_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="Remove Background"]'
    REMOVE_OBJECTS_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="Remove Objects"]'
    AI_ENHANCE_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="AI Enhance"]'
    AI_EXPAND_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="AI Expand"]'
    BASIC_EDIT_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="Basic Edit"]'
    AI_GENERATE_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="AI Generate"]'
    AI_FILTERS_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="AI Filters"]'
    AI_FILL_BANNER_XPATH = f'//android.widget.TextView[@resource-id="{app_package}:id/tv_basic_tools" and @text="AI Fill"]'
    HOME_TAB_ID = f"{app_package}:id/ll_home"
    TEMPLATE_TAB_ID = f"{app_package}:id/ll_template"
    AI_FILTERS_TAB_ID = f"{app_package}:id/ll_ai_filter"
    AI_GENERATE_TAB_ID = f"{app_package}:id/ll_ai_generate"
    CL_BASIC_TOOLS_ID = f"{app_package}:id/cl_basic_tools"
    CV_HOME_INTRO_ID = f"{app_package}:id/cv_home_intro"
    FL_COVER_ID = f"{app_package}:id/fl_cover"
    FL_SECONDARY_SCROLL_INDICATOR_ID = f"{app_package}:id/fl_secondary_scroll_indicator"
    IV_BASIC_TOOLS_ID = f"{app_package}:id/iv_basic_tools"
    IV_SECONDARY_ICON_ID = f"{app_package}:id/iv_secondary_icon"
    LL_EDIT_VIDEO_ID = f"{app_package}:id/ll_edit_video"
    LL_FRAME_THEME_SECTION_ID = f"{app_package}:id/ll_frame_theme_section"
    LL_HOME_FEATURE_STACK_ID = f"{app_package}:id/ll_home_feature_stack"
    LL_PRIMARY_ACTIONS_SECTION_ID = f"{app_package}:id/ll_primary_actions_section"
    LL_SECONDARY_ACTIONS_SECTION_ID = f"{app_package}:id/ll_secondary_actions_section"
    RV_AI_CREATOR_ID = f"{app_package}:id/rv_ai_creator"
    RV_AI_FILTERS_ID = f"{app_package}:id/rv_ai_filters"
    RV_BASIC_TOOLS_ID = f"{app_package}:id/rv_basic_tools"
    RV_DESIGN_ID = f"{app_package}:id/rv_design"
    RV_FRAME_THEME_ID = f"{app_package}:id/rv_frame_theme"
    TV_EDIT_VIDEOS_ID = f"{app_package}:id/tv_edit_videos"
    TV_AFTER_AFTER_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_after' and @text='After']"
    TV_AI_CREATOR_AI_CREATOR_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_ai_creator' and @text='AI creator']"
    TV_BASIC_TOOLS_AI_TOOLS_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_basic_tools' and @text='AI tools']"
    TV_BEFORE_BEFORE_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_before' and @text='Before']"
    TV_FRAME_THEME_TITLE_FRAME_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_frame_theme_title' and @text='Frame']"
    TV_SECONDARY_BADGE_HOT_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_secondary_badge' and @text='Hot']"
    TV_SECONDARY_BADGE_NEW_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_secondary_badge' and @text='New']"
    TV_SECONDARY_TITLE_AI_BACKGROUND_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_secondary_title' and @text='AI Background']"
    TV_SECONDARY_TITLE_HSL_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_secondary_title' and @text='HSL']"
    TV_SECONDARY_TITLE_PARTIAL_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_secondary_title' and @text='Partial']"
    TV_SHOW_AI_FILTER_SEE_ALL_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_show_ai_filter' and @text='See All']"
    TV_TOP_TITLE_AI_FILTERS_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_top_title' and @text='AI Filters']"
    TV_TOP_TITLE_ENHANCE_QUALITY_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_top_title' and @text='Enhance Quality']"
    TV_TOP_TITLE_REMOVE_BACKGROUND_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_top_title' and @text='Remove Background']"
    TV_TOP_TITLE_REMOVE_OBJECTS_XPATH = f"//android.widget.TextView[@resource-id='{app_package}:id/tv_top_title' and @text='Remove Objects']"
    TEXTVIEW_AI_FILTERS_XPATH = "//android.widget.TextView[@text='AI Filters']"
    TEXTVIEW_DESIGN_XPATH = "//android.widget.TextView[@text='Design']"
    TEXTVIEW_HOT_XPATH = "//android.widget.TextView[@text='Hot']"
    TEXTVIEW_REMOVE_BACKGROUND_XPATH = "//android.widget.TextView[@text='Remove Background']"
    TEXTVIEW_REMOVE_OBJECTS_XPATH = "//android.widget.TextView[@text='Remove Objects']"
    TEXTVIEW_VIDEO_DESCRIPTION_XPATH = "//android.widget.TextView[@text='Remove any unwanted content, enhance and transform videos']"
    TEXTVIEW_START_EDITING_XPATH = "//android.widget.TextView[@text='Start Editing']"
    TEXTVIEW_VIDEO_OBJECT_REMOVER_XPATH = "//android.widget.TextView[@text='Video Object Remover']"

    @staticmethod
    def root():
        return AppiumBy.ID, HomePageLocators.ROOT_ID

    @staticmethod
    def menu_button():
        return AppiumBy.ID, HomePageLocators.MENU_BUTTON_ID

    @staticmethod
    def pro_button():
        return AppiumBy.ID, HomePageLocators.PRO_BUTTON_ID

    @staticmethod
    def cover():
        return AppiumBy.ID, HomePageLocators.COVER_ID

    @staticmethod
    def cover_title():
        return AppiumBy.ID, HomePageLocators.COVER_TITLE_ID

    @staticmethod
    def try_now_button():
        return AppiumBy.ID, HomePageLocators.TRY_NOW_BUTTON_ID

    @staticmethod
    def remove_objects_button():
        return AppiumBy.ID, HomePageLocators.REMOVE_OBJECTS_BUTTON_ID

    @staticmethod
    def remove_background_button():
        return AppiumBy.ID, HomePageLocators.REMOVE_BACKGROUND_BUTTON_ID

    @staticmethod
    def start_editing_button():
        return AppiumBy.ID, HomePageLocators.START_EDITING_BUTTON_ID

    @staticmethod
    def secondary_actions_scrollview():
        return AppiumBy.ID, HomePageLocators.SECONDARY_ACTIONS_SCROLLVIEW_ID

    @staticmethod
    def ai_enhance_button():
        return AppiumBy.XPATH, HomePageLocators.AI_ENHANCE_BUTTON_XPATH

    @staticmethod
    def ai_replace_button():
        return AppiumBy.XPATH, HomePageLocators.AI_REPLACE_BUTTON_XPATH

    @staticmethod
    def collage_button():
        return AppiumBy.XPATH, HomePageLocators.COLLAGE_BUTTON_XPATH

    @staticmethod
    def design_button():
        return AppiumBy.XPATH, HomePageLocators.DESIGN_BUTTON_XPATH

    @staticmethod
    def filter_button():
        return AppiumBy.XPATH, HomePageLocators.FILTER_BUTTON_XPATH

    @staticmethod
    def blur_button():
        return AppiumBy.XPATH, HomePageLocators.BLUR_BUTTON_XPATH

    @staticmethod
    def brushes_button():
        return AppiumBy.XPATH, HomePageLocators.BRUSHES_BUTTON_XPATH

    @staticmethod
    def crop_button():
        return AppiumBy.XPATH, HomePageLocators.CROP_BUTTON_XPATH

    @staticmethod
    def sticker_button():
        return AppiumBy.XPATH, HomePageLocators.STICKER_BUTTON_XPATH

    @staticmethod
    def ai_filters_button():
        return AppiumBy.XPATH, HomePageLocators.AI_FILTERS_BUTTON_XPATH

    @staticmethod
    def ai_expand_button():
        return AppiumBy.XPATH, HomePageLocators.AI_EXPAND_BUTTON_XPATH

    @staticmethod
    def ai_generate_button():
        return AppiumBy.XPATH, HomePageLocators.AI_GENERATE_BUTTON_XPATH

    @staticmethod
    def frame_button():
        return AppiumBy.XPATH, HomePageLocators.FRAME_BUTTON_XPATH

    @staticmethod
    def adjust_button():
        return AppiumBy.XPATH, HomePageLocators.ADJUST_BUTTON_XPATH

    @staticmethod
    def texture_button():
        return AppiumBy.XPATH, HomePageLocators.TEXTURE_BUTTON_XPATH

    @staticmethod
    def reshape_button():
        return AppiumBy.XPATH, HomePageLocators.RESHAPE_BUTTON_XPATH

    @staticmethod
    def text_button():
        return AppiumBy.XPATH, HomePageLocators.TEXT_BUTTON_XPATH

    @staticmethod
    def basic_edit_button():
        return AppiumBy.XPATH, HomePageLocators.BASIC_EDIT_BUTTON_XPATH

    @staticmethod
    def remove_background_banner():
        return AppiumBy.XPATH, HomePageLocators.REMOVE_BACKGROUND_BANNER_XPATH

    @staticmethod
    def remove_objects_banner():
        return AppiumBy.XPATH, HomePageLocators.REMOVE_OBJECTS_BANNER_XPATH

    @staticmethod
    def ai_enhance_banner():
        return AppiumBy.XPATH, HomePageLocators.AI_ENHANCE_BANNER_XPATH

    @staticmethod
    def ai_expand_banner():
        return AppiumBy.XPATH, HomePageLocators.AI_EXPAND_BANNER_XPATH

    @staticmethod
    def basic_edit_banner():
        return AppiumBy.XPATH, HomePageLocators.BASIC_EDIT_BANNER_XPATH

    @staticmethod
    def ai_generate_banner():
        return AppiumBy.XPATH, HomePageLocators.AI_GENERATE_BANNER_XPATH

    @staticmethod
    def ai_filters_banner():
        return AppiumBy.XPATH, HomePageLocators.AI_FILTERS_BANNER_XPATH

    @staticmethod
    def ai_fill_banner():
        return AppiumBy.XPATH, HomePageLocators.AI_FILL_BANNER_XPATH

    @staticmethod
    def home_tab():
        return AppiumBy.ID, HomePageLocators.HOME_TAB_ID

    @staticmethod
    def template_tab():
        return AppiumBy.ID, HomePageLocators.TEMPLATE_TAB_ID

    @staticmethod
    def ai_filters_tab():
        return AppiumBy.ID, HomePageLocators.AI_FILTERS_TAB_ID

    @staticmethod
    def ai_generate_tab():
        return AppiumBy.ID, HomePageLocators.AI_GENERATE_TAB_ID

    @staticmethod
    def cl_basic_tools():
        return AppiumBy.ID, HomePageLocators.CL_BASIC_TOOLS_ID

    @staticmethod
    def cv_home_intro():
        return AppiumBy.ID, HomePageLocators.CV_HOME_INTRO_ID

    @staticmethod
    def fl_cover():
        return AppiumBy.ID, HomePageLocators.FL_COVER_ID

    @staticmethod
    def fl_secondary_scroll_indicator():
        return AppiumBy.ID, HomePageLocators.FL_SECONDARY_SCROLL_INDICATOR_ID

    @staticmethod
    def iv_basic_tools():
        return AppiumBy.ID, HomePageLocators.IV_BASIC_TOOLS_ID

    @staticmethod
    def iv_secondary_icon():
        return AppiumBy.ID, HomePageLocators.IV_SECONDARY_ICON_ID

    @staticmethod
    def ll_edit_video():
        return AppiumBy.ID, HomePageLocators.LL_EDIT_VIDEO_ID

    @staticmethod
    def ll_frame_theme_section():
        return AppiumBy.ID, HomePageLocators.LL_FRAME_THEME_SECTION_ID

    @staticmethod
    def ll_home_feature_stack():
        return AppiumBy.ID, HomePageLocators.LL_HOME_FEATURE_STACK_ID

    @staticmethod
    def ll_primary_actions_section():
        return AppiumBy.ID, HomePageLocators.LL_PRIMARY_ACTIONS_SECTION_ID

    @staticmethod
    def ll_secondary_actions_section():
        return AppiumBy.ID, HomePageLocators.LL_SECONDARY_ACTIONS_SECTION_ID

    @staticmethod
    def rv_ai_creator():
        return AppiumBy.ID, HomePageLocators.RV_AI_CREATOR_ID

    @staticmethod
    def rv_ai_filters():
        return AppiumBy.ID, HomePageLocators.RV_AI_FILTERS_ID

    @staticmethod
    def rv_basic_tools():
        return AppiumBy.ID, HomePageLocators.RV_BASIC_TOOLS_ID

    @staticmethod
    def rv_design():
        return AppiumBy.ID, HomePageLocators.RV_DESIGN_ID

    @staticmethod
    def rv_frame_theme():
        return AppiumBy.ID, HomePageLocators.RV_FRAME_THEME_ID

    @staticmethod
    def tv_edit_videos():
        return AppiumBy.ID, HomePageLocators.TV_EDIT_VIDEOS_ID

    @staticmethod
    def tv_after_after():
        return AppiumBy.XPATH, HomePageLocators.TV_AFTER_AFTER_XPATH

    @staticmethod
    def tv_ai_creator_ai_creator():
        return AppiumBy.XPATH, HomePageLocators.TV_AI_CREATOR_AI_CREATOR_XPATH

    @staticmethod
    def tv_basic_tools_ai_tools():
        return AppiumBy.XPATH, HomePageLocators.TV_BASIC_TOOLS_AI_TOOLS_XPATH

    @staticmethod
    def tv_before_before():
        return AppiumBy.XPATH, HomePageLocators.TV_BEFORE_BEFORE_XPATH

    @staticmethod
    def tv_frame_theme_title_frame():
        return AppiumBy.XPATH, HomePageLocators.TV_FRAME_THEME_TITLE_FRAME_XPATH

    @staticmethod
    def tv_secondary_badge_hot():
        return AppiumBy.XPATH, HomePageLocators.TV_SECONDARY_BADGE_HOT_XPATH

    @staticmethod
    def tv_secondary_badge_new():
        return AppiumBy.XPATH, HomePageLocators.TV_SECONDARY_BADGE_NEW_XPATH

    @staticmethod
    def tv_secondary_title_ai_background():
        return AppiumBy.XPATH, HomePageLocators.TV_SECONDARY_TITLE_AI_BACKGROUND_XPATH

    @staticmethod
    def tv_secondary_title_hsl():
        return AppiumBy.XPATH, HomePageLocators.TV_SECONDARY_TITLE_HSL_XPATH

    @staticmethod
    def tv_secondary_title_partial():
        return AppiumBy.XPATH, HomePageLocators.TV_SECONDARY_TITLE_PARTIAL_XPATH

    @staticmethod
    def tv_show_ai_filter_see_all():
        return AppiumBy.XPATH, HomePageLocators.TV_SHOW_AI_FILTER_SEE_ALL_XPATH

    @staticmethod
    def tv_top_title_ai_filters():
        return AppiumBy.XPATH, HomePageLocators.TV_TOP_TITLE_AI_FILTERS_XPATH

    @staticmethod
    def tv_top_title_enhance_quality():
        return AppiumBy.XPATH, HomePageLocators.TV_TOP_TITLE_ENHANCE_QUALITY_XPATH

    @staticmethod
    def tv_top_title_remove_background():
        return AppiumBy.XPATH, HomePageLocators.TV_TOP_TITLE_REMOVE_BACKGROUND_XPATH

    @staticmethod
    def tv_top_title_remove_objects():
        return AppiumBy.XPATH, HomePageLocators.TV_TOP_TITLE_REMOVE_OBJECTS_XPATH

    @staticmethod
    def textview_ai_filters():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_AI_FILTERS_XPATH

    @staticmethod
    def textview_design():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_DESIGN_XPATH

    @staticmethod
    def textview_hot():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_HOT_XPATH

    @staticmethod
    def textview_remove_background():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_REMOVE_BACKGROUND_XPATH

    @staticmethod
    def textview_remove_objects():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_REMOVE_OBJECTS_XPATH

    @staticmethod
    def textview_video_description():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_VIDEO_DESCRIPTION_XPATH

    @staticmethod
    def textview_start_editing():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_START_EDITING_XPATH

    @staticmethod
    def textview_video_object_remover():
        return AppiumBy.XPATH, HomePageLocators.TEXTVIEW_VIDEO_OBJECT_REMOVER_XPATH
