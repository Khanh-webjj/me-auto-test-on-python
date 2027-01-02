from appium.webdriver.common.appiumby import AppiumBy

from core.util.config import Config


class PhotoEditorPageLocators:
    app_package = Config().app_package

    ROOT_ID = f"{app_package}:id/photo_editor_root"
    MAIN_PANEL_ID = f"{app_package}:id/cl_photo_editor_tools"
    MAIN_PANEL_HORIZONTAL_SCROLL_VIEW_ID = f"{app_package}:id/hsv_main_tools"
    LAYER_BUTTON_XPATH = f"//androidx.cardview.widget.CardView[@resource-id='{app_package}:id/btn_layer']/android.widget.ImageView"
    INSERT_BUTTON_ID = f"{app_package}:id/ll_add"
    CROP_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_crop']/android.widget.FrameLayout"
    CLEANUP_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_cleanup']/android.view.ViewGroup"
    RESHAPE_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_reshape']/android.view.ViewGroup"
    AI_ENHANCE_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_enhance']/android.view.ViewGroup"
    AI_EXPAND_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_expand']/android.view.ViewGroup"
    ADJUST_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_adjust']/android.view.ViewGroup"
    PARTIAL_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_partial']/android.view.ViewGroup"
    HSL_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_hsl']/android.view.ViewGroup"
    WB_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_white_balance']/android.view.ViewGroup"
    FILTER_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_filter']/android.view.ViewGroup"
    BLUR_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_blur']/android.view.ViewGroup"
    TEXTURE_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_texture']/android.view.ViewGroup"
    FRAME_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_frame']/android.widget.FrameLayout"
    BRUSHES_BUTTON_XPATH = f"//android.widget.LinearLayout[@resource-id='{app_package}:id/tab_brush']/android.widget.FrameLayout"
    CANVAS_ID = f"{app_package}:id/meCanvas"
    BACK_BUTTON_ID = f"{app_package}:id/btn_back"
    UNDO_BUTTON_ID = f"{app_package}:id/ib_undo"
    REDO_BUTTON_ID = f"{app_package}:id/ib_redo"
    COMPARE_BUTTON_ID = f"{app_package}:id/ib_compare"
    SAVE_BUTTON_ID = f"{app_package}:id/btn_save"
    BTN_LAYER_ID = f"{app_package}:id/btn_layer"
    FL_BOTTOM_CONTENT_ID = f"{app_package}:id/fl_bottom_content"
    FL_MAIN_TOOLS_CONTAINER_ID = f"{app_package}:id/fl_main_tools_container"
    FL_TOOL_ADD_ID = f"{app_package}:id/fl_tool_add"
    IV_MAIN_TAB_ADJUST_ICON_ID = f"{app_package}:id/iv_main_tab_adjust_icon"
    IV_MAIN_TAB_BLUR_ICON_ID = f"{app_package}:id/iv_main_tab_blur_icon"
    IV_MAIN_TAB_FILTER_ICON_ID = f"{app_package}:id/iv_main_tab_filter_icon"
    IV_MAIN_TAB_HSL_ICON_ID = f"{app_package}:id/iv_main_tab_hsl_icon"
    IV_MAIN_TAB_PARTIAL_ICON_ID = f"{app_package}:id/iv_main_tab_partial_icon"
    IV_MAIN_TAB_WHITE_BALANCE_ICON_ID = f"{app_package}:id/iv_main_tab_white_balance_icon"
    IV_TOOL_ADD_ID = f"{app_package}:id/iv_tool_add"
    LL_MAIN_TOOLS_ID = f"{app_package}:id/ll_main_tools"
    PHOTO_EDITOR_BOTTOM_CONTAINER_ID = f"{app_package}:id/photo_editor_bottom_container"
    PHOTO_EDITOR_CANVAS_CONTAINER_ID = f"{app_package}:id/photo_editor_canvas_container"
    PHOTO_EDITOR_CENTER_ACTIONS_ID = f"{app_package}:id/photo_editor_center_actions"
    PHOTO_EDITOR_TOP_ACTIONS_ID = f"{app_package}:id/photo_editor_top_actions"
    PHOTO_EDITOR_TOP_BAR_ID = f"{app_package}:id/photo_editor_top_bar"
    TAB_ADJUST_ID = f"{app_package}:id/tab_adjust"
    TAB_BLUR_ID = f"{app_package}:id/tab_blur"
    TAB_ENHANCE_ID = f"{app_package}:id/tab_enhance"
    TAB_EXPAND_ID = f"{app_package}:id/tab_expand"
    TAB_FILTER_ID = f"{app_package}:id/tab_filter"
    TAB_HSL_ID = f"{app_package}:id/tab_hsl"
    TAB_PARTIAL_ID = f"{app_package}:id/tab_partial"
    TAB_WHITE_BALANCE_ID = f"{app_package}:id/tab_white_balance"
    TV_TOOL_ADD_ID = f"{app_package}:id/tv_tool_add"
    TEXTVIEW_AI_ENHANCE_XPATH = "//android.widget.TextView[@text='AI Enhance']"
    TEXTVIEW_AI_EXPAND_XPATH = "//android.widget.TextView[@text='AI Expand']"
    TEXTVIEW_ADJUST_XPATH = "//android.widget.TextView[@text='Adjust']"
    TEXTVIEW_BLUR_XPATH = "//android.widget.TextView[@text='Blur']"
    TEXTVIEW_FILTER_XPATH = "//android.widget.TextView[@text='Filter']"
    TEXTVIEW_HSL_XPATH = "//android.widget.TextView[@text='HSL']"
    TEXTVIEW_PARTIAL_XPATH = "//android.widget.TextView[@text='Partial']"
    TEXTVIEW_W_B_XPATH = "//android.widget.TextView[@text='W/B']"
    TV_TAB_ENHANCE_ADS_ID = f"{app_package}:id/tv_tab_enhance_ads"
    TV_TAB_EXPAND_ADS_ID = f"{app_package}:id/tv_tab_expand_ads"
    TEXTVIEW_CROP_XPATH = "//android.widget.TextView[@text='Crop']"
    IV_MAIN_TAB_RESHAPE_ICON_ID = f"{app_package}:id/iv_main_tab_reshape_icon"
    TAB_CLEANUP_ID = f"{app_package}:id/tab_cleanup"
    TAB_CROP_ID = f"{app_package}:id/tab_crop"
    TAB_RESHAPE_ID = f"{app_package}:id/tab_reshape"
    TEXTVIEW_CLEANUP_XPATH = "//android.widget.TextView[@text='Cleanup']"
    TEXTVIEW_RESHAPE_XPATH = "//android.widget.TextView[@text='Reshape']"
    LL_PANEL_HEADER_ID = f"{app_package}:id/ll_panel_header"
    PHOTO_EDITOR_PANEL_CONTAINER_ID = f"{app_package}:id/photo_editor_panel_container"
    TV_PANEL_DONE_ID = f"{app_package}:id/tv_panel_done"
    TV_PANEL_TITLE_ID = f"{app_package}:id/tv_panel_title"
    TV_TAB_CLEANUP_ADS_ID = f"{app_package}:id/tv_tab_cleanup_ads"
    IV_MAIN_TAB_TEXTURE_ICON_ID = f"{app_package}:id/iv_main_tab_texture_icon"
    TAB_BRUSH_ID = f"{app_package}:id/tab_brush"
    TAB_FRAME_ID = f"{app_package}:id/tab_frame"
    TAB_TEXTURE_ID = f"{app_package}:id/tab_texture"
    TEXTVIEW_BRUSHES_XPATH = "//android.widget.TextView[@text='Brushes']"
    TEXTVIEW_FRAME_XPATH = "//android.widget.TextView[@text='Frame']"
    TEXTVIEW_TEXTURE_XPATH = "//android.widget.TextView[@text='Texture']"
    BTN_CANCEL_ID = f"{app_package}:id/btn_cancel"
    BTN_DONE_ID = f"{app_package}:id/btn_done"
    BTN_COMPARE_ID = f"{app_package}:id/btn_compare"
    BTN_RESET_ID = f"{app_package}:id/btn_reset"
    CV_PREVIEW_TOOL_ID = f"{app_package}:id/cv_preview_tool"
    IV_PREVIEW_TOOL_ID = f"{app_package}:id/iv_preview_tool"
    SW_PANEL_TOGGLE_ID = f"{app_package}:id/sw_panel_toggle"
    BTN_REDO_ID = f"{app_package}:id/btn_redo"
    BTN_UNDO_ID = f"{app_package}:id/btn_undo"
    TV_COMPACT_LABEL_ID = f"{app_package}:id/tv_compact_label"
    TV_COMPACT_VALUE_ID = f"{app_package}:id/tv_compact_value"
    TV_EMPTY_HINT_ID = f"{app_package}:id/tv_empty_hint"
    TV_PANEL_RESTORE_ID = f"{app_package}:id/tv_panel_restore"

    @staticmethod
    def root():
        return AppiumBy.ID, PhotoEditorPageLocators.ROOT_ID

    @staticmethod
    def main_panel():
        return AppiumBy.ID, PhotoEditorPageLocators.MAIN_PANEL_ID

    @staticmethod
    def main_panel_horizontal_scroll_view():
        return AppiumBy.ID, PhotoEditorPageLocators.MAIN_PANEL_HORIZONTAL_SCROLL_VIEW_ID

    @staticmethod
    def layer_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.LAYER_BUTTON_XPATH

    @staticmethod
    def insert_button():
        return AppiumBy.ID, PhotoEditorPageLocators.INSERT_BUTTON_ID

    @staticmethod
    def crop_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.CROP_BUTTON_XPATH

    @staticmethod
    def cleanup_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.CLEANUP_BUTTON_XPATH

    @staticmethod
    def reshape_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.RESHAPE_BUTTON_XPATH

    @staticmethod
    def ai_enhance_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.AI_ENHANCE_BUTTON_XPATH

    @staticmethod
    def ai_expand_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.AI_EXPAND_BUTTON_XPATH

    @staticmethod
    def adjust_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.ADJUST_BUTTON_XPATH

    @staticmethod
    def partial_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.PARTIAL_BUTTON_XPATH

    @staticmethod
    def hsl_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.HSL_BUTTON_XPATH

    @staticmethod
    def wb_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.WB_BUTTON_XPATH

    @staticmethod
    def filter_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.FILTER_BUTTON_XPATH

    @staticmethod
    def blur_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.BLUR_BUTTON_XPATH

    @staticmethod
    def texture_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTURE_BUTTON_XPATH

    @staticmethod
    def frame_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.FRAME_BUTTON_XPATH

    @staticmethod
    def brushes_button():
        return AppiumBy.XPATH, PhotoEditorPageLocators.BRUSHES_BUTTON_XPATH

    @staticmethod
    def canvas():
        return AppiumBy.ID, PhotoEditorPageLocators.CANVAS_ID

    @staticmethod
    def back_button():
        return AppiumBy.ID, PhotoEditorPageLocators.BACK_BUTTON_ID

    @staticmethod
    def undo_button():
        return AppiumBy.ID, PhotoEditorPageLocators.UNDO_BUTTON_ID

    @staticmethod
    def redo_button():
        return AppiumBy.ID, PhotoEditorPageLocators.REDO_BUTTON_ID

    @staticmethod
    def compare_button():
        return AppiumBy.ID, PhotoEditorPageLocators.COMPARE_BUTTON_ID

    @staticmethod
    def save_button():
        return AppiumBy.ID, PhotoEditorPageLocators.SAVE_BUTTON_ID

    @staticmethod
    def btn_layer():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_LAYER_ID

    @staticmethod
    def fl_bottom_content():
        return AppiumBy.ID, PhotoEditorPageLocators.FL_BOTTOM_CONTENT_ID

    @staticmethod
    def fl_main_tools_container():
        return AppiumBy.ID, PhotoEditorPageLocators.FL_MAIN_TOOLS_CONTAINER_ID

    @staticmethod
    def fl_tool_add():
        return AppiumBy.ID, PhotoEditorPageLocators.FL_TOOL_ADD_ID

    @staticmethod
    def iv_main_tab_adjust_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_ADJUST_ICON_ID

    @staticmethod
    def iv_main_tab_blur_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_BLUR_ICON_ID

    @staticmethod
    def iv_main_tab_filter_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_FILTER_ICON_ID

    @staticmethod
    def iv_main_tab_hsl_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_HSL_ICON_ID

    @staticmethod
    def iv_main_tab_partial_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_PARTIAL_ICON_ID

    @staticmethod
    def iv_main_tab_white_balance_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_WHITE_BALANCE_ICON_ID

    @staticmethod
    def iv_tool_add():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_TOOL_ADD_ID

    @staticmethod
    def ll_main_tools():
        return AppiumBy.ID, PhotoEditorPageLocators.LL_MAIN_TOOLS_ID

    @staticmethod
    def photo_editor_bottom_container():
        return AppiumBy.ID, PhotoEditorPageLocators.PHOTO_EDITOR_BOTTOM_CONTAINER_ID

    @staticmethod
    def photo_editor_canvas_container():
        return AppiumBy.ID, PhotoEditorPageLocators.PHOTO_EDITOR_CANVAS_CONTAINER_ID

    @staticmethod
    def photo_editor_center_actions():
        return AppiumBy.ID, PhotoEditorPageLocators.PHOTO_EDITOR_CENTER_ACTIONS_ID

    @staticmethod
    def photo_editor_top_actions():
        return AppiumBy.ID, PhotoEditorPageLocators.PHOTO_EDITOR_TOP_ACTIONS_ID

    @staticmethod
    def photo_editor_top_bar():
        return AppiumBy.ID, PhotoEditorPageLocators.PHOTO_EDITOR_TOP_BAR_ID

    @staticmethod
    def tab_adjust():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_ADJUST_ID

    @staticmethod
    def tab_blur():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_BLUR_ID

    @staticmethod
    def tab_enhance():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_ENHANCE_ID

    @staticmethod
    def tab_expand():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_EXPAND_ID

    @staticmethod
    def tab_filter():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_FILTER_ID

    @staticmethod
    def tab_hsl():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_HSL_ID

    @staticmethod
    def tab_partial():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_PARTIAL_ID

    @staticmethod
    def tab_white_balance():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_WHITE_BALANCE_ID

    @staticmethod
    def tv_tool_add():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_TOOL_ADD_ID

    @staticmethod
    def textview_ai_enhance():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_AI_ENHANCE_XPATH

    @staticmethod
    def textview_ai_expand():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_AI_EXPAND_XPATH

    @staticmethod
    def textview_adjust():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_ADJUST_XPATH

    @staticmethod
    def textview_blur():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_BLUR_XPATH

    @staticmethod
    def textview_filter():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_FILTER_XPATH

    @staticmethod
    def textview_hsl():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_HSL_XPATH

    @staticmethod
    def textview_partial():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_PARTIAL_XPATH

    @staticmethod
    def textview_w_b():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_W_B_XPATH

    @staticmethod
    def tv_tab_enhance_ads():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_TAB_ENHANCE_ADS_ID

    @staticmethod
    def tv_tab_expand_ads():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_TAB_EXPAND_ADS_ID

    @staticmethod
    def textview_crop():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_CROP_XPATH

    @staticmethod
    def iv_main_tab_reshape_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_RESHAPE_ICON_ID

    @staticmethod
    def tab_cleanup():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_CLEANUP_ID

    @staticmethod
    def tab_crop():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_CROP_ID

    @staticmethod
    def tab_reshape():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_RESHAPE_ID

    @staticmethod
    def textview_cleanup():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_CLEANUP_XPATH

    @staticmethod
    def textview_reshape():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_RESHAPE_XPATH

    @staticmethod
    def ll_panel_header():
        return AppiumBy.ID, PhotoEditorPageLocators.LL_PANEL_HEADER_ID

    @staticmethod
    def photo_editor_panel_container():
        return AppiumBy.ID, PhotoEditorPageLocators.PHOTO_EDITOR_PANEL_CONTAINER_ID

    @staticmethod
    def tv_panel_done():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_PANEL_DONE_ID

    @staticmethod
    def tv_panel_title():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_PANEL_TITLE_ID

    @staticmethod
    def tv_tab_cleanup_ads():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_TAB_CLEANUP_ADS_ID

    @staticmethod
    def iv_main_tab_texture_icon():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_MAIN_TAB_TEXTURE_ICON_ID

    @staticmethod
    def tab_brush():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_BRUSH_ID

    @staticmethod
    def tab_frame():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_FRAME_ID

    @staticmethod
    def tab_texture():
        return AppiumBy.ID, PhotoEditorPageLocators.TAB_TEXTURE_ID

    @staticmethod
    def textview_brushes():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_BRUSHES_XPATH

    @staticmethod
    def textview_frame():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_FRAME_XPATH

    @staticmethod
    def textview_texture():
        return AppiumBy.XPATH, PhotoEditorPageLocators.TEXTVIEW_TEXTURE_XPATH

    @staticmethod
    def btn_cancel():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_CANCEL_ID

    @staticmethod
    def btn_done():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_DONE_ID

    @staticmethod
    def btn_compare():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_COMPARE_ID

    @staticmethod
    def btn_reset():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_RESET_ID

    @staticmethod
    def cv_preview_tool():
        return AppiumBy.ID, PhotoEditorPageLocators.CV_PREVIEW_TOOL_ID

    @staticmethod
    def iv_preview_tool():
        return AppiumBy.ID, PhotoEditorPageLocators.IV_PREVIEW_TOOL_ID

    @staticmethod
    def sw_panel_toggle():
        return AppiumBy.ID, PhotoEditorPageLocators.SW_PANEL_TOGGLE_ID

    @staticmethod
    def btn_redo():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_REDO_ID

    @staticmethod
    def btn_undo():
        return AppiumBy.ID, PhotoEditorPageLocators.BTN_UNDO_ID

    @staticmethod
    def tv_compact_label():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_COMPACT_LABEL_ID

    @staticmethod
    def tv_compact_value():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_COMPACT_VALUE_ID

    @staticmethod
    def tv_empty_hint():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_EMPTY_HINT_ID

    @staticmethod
    def tv_panel_restore():
        return AppiumBy.ID, PhotoEditorPageLocators.TV_PANEL_RESTORE_ID
