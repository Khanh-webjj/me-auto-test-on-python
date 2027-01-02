# Locators Catalog — Magic Eraser (`com.duygiangdg.magiceraser`)

- **Nguồn dữ liệu:** `reports/xml_snapshots/*.xml` (`31` XML snapshots trên `emulator-5554`, `Pixel_10_Pro_Fold`, Android `17` / API `37`).
- **Tổng locator duy nhất (100% độ phủ):** `514`
- **Cách tổ chức (bám sát POM):**
  1. **Shared Components:** chỉ gồm locator dùng ở **≥ 2 nhóm màn hình khác nhau** (tuple độc lập `(AppiumBy.*, value)`).
  2. **Onboarding Template:** gộp `onboarding_1..4` thành 1 mục + bảng text khác nhau.
  3. **Photo Editor Shell (`PhotoEditorMainPanel`):** gom locator lặp trong `photo_editor_main` + các `editor_*` sub-panel.
  4. **Screen-specific Sections:** mỗi màn/panel chỉ liệt kê locator riêng + 1 dòng ghi chú nhóm dùng kèm.

## Tóm tắt phân nhóm

| Nhóm | Số locator | Ghi chú |
|---|---:|---|
| **Shared Components (đa luồng)** | 44 | Dùng ở ≥ 2 nhóm màn (`home`, `home_menu`, `tabs`, `photo_editor`, `picker`, `billing`, `dialogs`, `onboarding`) |
| **Onboarding Template (`onboarding_1..4`)** | 10 | Chung 1 layout ID; bảng khác biệt text đính kèm |
| **Photo Editor Shell (`PhotoEditorMainPanel`)** | 78 | Lặp lại giữa `photo_editor_main` và các panel `editor_*` |
| **Gallery Picker Base (`photo_picker*`)** | 4 | Chỉ lặp lại trong nhóm `photo_picker` / `photo_picker_albums` |
| **Pro Feature Dialog (`editor_ai_enhance` / `editor_ai_expand`)** | 4 | Dùng chung dialog `Pro Feature` / `Watch Ads` |
| **Screen-specific (tất cả màn còn lại)** | 374 | Tổng locator chỉ xuất hiện ở 1 màn duy nhất |
| **Tổng cộng (không trùng)** | **514** | Khớp 100% độ phủ bản cũ |

## 1. Shared Components (dùng chung đa luồng)

> Gọi độc lập từ bất kỳ Page/Component nào (`A`, `B`): `A.find_element(*LOCATOR)`.

```python
from appium.webdriver.common.appiumby import AppiumBy

APP_PACKAGE = "com.duygiangdg.magiceraser"

IV_PREVIEW = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_preview")
CV_CONTENT = (AppiumBy.ID, f"{APP_PACKAGE}:id/cv_content")
IV_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_icon")
TV_CANCEL = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_cancel")
IV_IMAGE_AFTER = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_image_after")
IV_IMAGE_BEFORE = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_image_before")
BV_BOTTOM_BAR = (AppiumBy.ID, f"{APP_PACKAGE}:id/bv_bottom_bar")
IV_AI_FILTER = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_ai_filter")
IV_AI_GENERATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_ai_generate")
IV_HOME = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_home")
IV_MENU = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_menu")
IV_PRO = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_pro")
IV_TEMPLATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_template")
LL_AI_FILTER = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_ai_filter")
LL_AI_GENERATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_ai_generate")
LL_BOTTOM_BAR_CONTENT = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_bottom_bar_content")
LL_HOME = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_home")
LL_TEMPLATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_template")
LL_TOOLBAR_CONTENT = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_toolbar_content")
LL_TOOLBAR_HEADER = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_toolbar_header")
SV_FRAGMENT = (AppiumBy.ID, f"{APP_PACKAGE}:id/sv_fragment")
TV_AI_FILTER = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_ai_filter")
TV_AI_GENERATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_ai_generate")
TV_APP_NAME = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_app_name")
TV_HOME = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_home")
TV_TEMPLATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_template")
NAVIGATE_UP = (AppiumBy.ACCESSIBILITY_ID, 'Navigate up')
CV_FILTER_OUTLINE = (AppiumBy.ID, f"{APP_PACKAGE}:id/cv_filter_outline")
SV_HOME = (AppiumBy.ID, f"{APP_PACKAGE}:id/sv_home")
IV_FILTER = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_filter")
IV_PRO_TAG = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_pro_tag")
RV_FILTERS = (AppiumBy.ID, f"{APP_PACKAGE}:id/rv_filters")
RV_TEMPLATE = (AppiumBy.ID, f"{APP_PACKAGE}:id/rv_template")
RV_TEMPLATE_GROUPS = (AppiumBy.ID, f"{APP_PACKAGE}:id/rv_template_groups")
VW_OVERLAY = (AppiumBy.ID, f"{APP_PACKAGE}:id/vw_overlay")
TV_FILTER_AFTERNOON = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Afternoon']")
TV_FILTER_GARDEN = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Garden']")
TV_FILTER_LIBRARY = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Library']")
TV_FILTER_MAPLE = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Maple']")
TV_FILTER_SAKURA = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Sakura']")
TV_FILTER_SNOW = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Snow']")
TV_FILTER_STARRY_NIGHT = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_filter' and @text='Starry Night']")
TV_SHOW_MORE_SEE_ALL = (AppiumBy.XPATH, f"//android.widget.TextView[@resource-id='{APP_PACKAGE}:id/tv_show_more' and @text='See All']")
TEXTVIEW_VERSION = (AppiumBy.XPATH, "//android.widget.TextView[@text='Version']")
```

| Constant | By | Value | Class | Text / Desc | Nhóm màn (count) |
|---|---|---|---|---|---|
| `IV_PREVIEW` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_preview` | `ImageView` |  | **3**: `home`, `photo_editor`, `tabs` |
| `CV_CONTENT` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_content` | `CardView` |  | **3**: `home`, `photo_editor`, `tabs` |
| `IV_ICON` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_icon` | `ImageView` |  | **3**: `billing`, `photo_editor`, `tabs` |
| `TV_CANCEL` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_cancel` | `TextView` | Cancel | **3**: `billing`, `dialogs`, `photo_editor` |
| `IV_IMAGE_AFTER` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_image_after` | `ImageView` |  | **2**: `home`, `onboarding` |
| `IV_IMAGE_BEFORE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_image_before` | `ImageView` |  | **2**: `home`, `onboarding` |
| `BV_BOTTOM_BAR` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/bv_bottom_bar` | `FrameLayout` |  | **2**: `home`, `tabs` |
| `IV_AI_FILTER` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_ai_filter` | `ImageView` |  | **2**: `home`, `tabs` |
| `IV_AI_GENERATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_ai_generate` | `ImageView` |  | **2**: `home`, `tabs` |
| `IV_HOME` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_home` | `ImageView` |  | **2**: `home`, `tabs` |
| `IV_MENU` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_menu` | `ImageView` |  | **2**: `home`, `tabs` |
| `IV_PRO` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_pro` | `ImageView` |  | **2**: `home`, `tabs` |
| `IV_TEMPLATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_template` | `ImageView` |  | **2**: `home`, `tabs` |
| `LL_AI_FILTER` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_ai_filter` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `LL_AI_GENERATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_ai_generate` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `LL_BOTTOM_BAR_CONTENT` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_bottom_bar_content` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `LL_HOME` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_home` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `LL_TEMPLATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_template` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `LL_TOOLBAR_CONTENT` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_toolbar_content` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `LL_TOOLBAR_HEADER` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_toolbar_header` | `LinearLayout` |  | **2**: `home`, `tabs` |
| `SV_FRAGMENT` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/sv_fragment` | `ScrollView` |  | **2**: `home`, `tabs` |
| `TV_AI_FILTER` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_ai_filter` | `TextView` | AI Filters | **2**: `home`, `tabs` |
| `TV_AI_GENERATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_ai_generate` | `TextView` | AI Generate | **2**: `home`, `tabs` |
| `TV_APP_NAME` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_app_name` | `TextView` | Magic Eraser | **2**: `home`, `tabs` |
| `TV_HOME` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_home` | `TextView` | Home | **2**: `home`, `tabs` |
| `TV_TEMPLATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_template` | `TextView` | Template | **2**: `home`, `tabs` |
| `NAVIGATE_UP` | `AppiumBy.ACCESSIBILITY_ID` | `Navigate up` | `ImageButton` | Navigate up | **2**: `home_menu`, `picker` |
| `CV_FILTER_OUTLINE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_filter_outline` | `FrameLayout` |  | **2**: `home`, `tabs` |
| `SV_HOME` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/sv_home` | `ScrollView` |  | **2**: `home`, `tabs` |
| `IV_FILTER` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_filter` | `ImageView` |  | **2**: `home`, `tabs` |
| `IV_PRO_TAG` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_pro_tag` | `ImageView` |  | **2**: `home`, `tabs` |
| `RV_FILTERS` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_filters` | `RecyclerView` |  | **2**: `photo_editor`, `tabs` |
| `RV_TEMPLATE` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_template` | `RecyclerView` |  | **2**: `photo_editor`, `tabs` |
| `RV_TEMPLATE_GROUPS` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_template_groups` | `RecyclerView` |  | **2**: `photo_editor`, `tabs` |
| `VW_OVERLAY` | `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/vw_overlay` | `View` |  | **2**: `billing`, `photo_editor` |
| `TV_FILTER_AFTERNOON` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Afternoon']` | `TextView` | Afternoon | **2**: `home`, `tabs` |
| `TV_FILTER_GARDEN` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Garden']` | `TextView` | Garden | **2**: `home`, `tabs` |
| `TV_FILTER_LIBRARY` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Library']` | `TextView` | Library | **2**: `home`, `tabs` |
| `TV_FILTER_MAPLE` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Maple']` | `TextView` | Maple | **2**: `home`, `tabs` |
| `TV_FILTER_SAKURA` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Sakura']` | `TextView` | Sakura | **2**: `home`, `tabs` |
| `TV_FILTER_SNOW` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Snow']` | `TextView` | Snow | **2**: `home`, `tabs` |
| `TV_FILTER_STARRY_NIGHT` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Starry Night']` | `TextView` | Starry Night | **2**: `home`, `tabs` |
| `TV_SHOW_MORE_SEE_ALL` | `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_show_more' and @text='See All']` | `TextView` | See All | **2**: `home`, `tabs` |
| `TEXTVIEW_VERSION` | `AppiumBy.XPATH` | `//android.widget.TextView[@text='Version']` | `TextView` | Version | **2**: `home_menu`, `tabs` |

## 2. Onboarding Template (`onboarding_1..4`)

- **Activity:** `.activities.OnboardActivity` | **Files:** `onboarding_1.xml` .. `onboarding_4.xml`
- **Dùng kèm:** Shared Components (nếu có: `IV_IMAGE_AFTER`, `IV_IMAGE_BEFORE`).

### Text khác biệt theo từng màn

| Màn | `tv_feature_title` | `tv_feature_desc` | `tv_onboard_continue` |
|---|---|---|---|
| `onboarding_1` | Easy Remove Object | Select unwanted objects and remove objects | Continue |
| `onboarding_2` | Enhance Quality | Elevate your images instantly—clarity and vibrance at your fingertips! | Continue |
| `onboarding_3` | Remove Background | Instantly clean up your pictures! Tap 'Remove Background' to make your photos stand out. | Continue |
| `onboarding_4` | AI Filter | Transform your images into various styles like anime, comic book, and more. | Continue |

### Locators chung của layout Onboarding

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_divider` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_image_slider` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_hand_slider` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_bottom_card` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_after` | `TextView` | After |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_before` | `TextView` | Before |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_feature_desc` | `TextView` | Select unwanted objects and remove objects |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_feature_title` | `TextView` | Easy Remove Object |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_onboard_continue` | `TextView` | Continue | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/vp_preview_images` | `ViewPager` |  |  |

## 3. Photo Editor Shell (`PhotoEditorMainPanel`)

- **Áp dụng cho:** `photo_editor_main` và các sub-panel `editor_*` (không gồm `editor_exit_dialog` và dialog `Pro Feature`).
- **Dùng kèm:** Shared Components (các nút có trong nhiều luồng như `btn_back`, `tv_panel_done`, `tv_cancel`...).

```python
BTN_BACK = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_back")
BTN_LAYER = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_layer")
BTN_SAVE = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_save")
CL_PHOTO_EDITOR_TOOLS = (AppiumBy.ID, f"{APP_PACKAGE}:id/cl_photo_editor_tools")
FL_BOTTOM_CONTENT = (AppiumBy.ID, f"{APP_PACKAGE}:id/fl_bottom_content")
FL_MAIN_TOOLS_CONTAINER = (AppiumBy.ID, f"{APP_PACKAGE}:id/fl_main_tools_container")
FL_TOOL_ADD = (AppiumBy.ID, f"{APP_PACKAGE}:id/fl_tool_add")
HSV_MAIN_TOOLS = (AppiumBy.ID, f"{APP_PACKAGE}:id/hsv_main_tools")
IB_COMPARE = (AppiumBy.ID, f"{APP_PACKAGE}:id/ib_compare")
IV_MAIN_TAB_ADJUST_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_adjust_icon")
IV_MAIN_TAB_BLUR_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_blur_icon")
IV_MAIN_TAB_FILTER_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_filter_icon")
IV_MAIN_TAB_HSL_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_hsl_icon")
IV_MAIN_TAB_PARTIAL_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_partial_icon")
IV_MAIN_TAB_WHITE_BALANCE_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_white_balance_icon")
IV_TOOL_ADD = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_tool_add")
LL_ADD = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_add")
LL_MAIN_TOOLS = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_main_tools")
MECANVAS = (AppiumBy.ID, f"{APP_PACKAGE}:id/meCanvas")
PHOTO_EDITOR_BOTTOM_CONTAINER = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_bottom_container")
PHOTO_EDITOR_CANVAS_CONTAINER = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_canvas_container")
PHOTO_EDITOR_CENTER_ACTIONS = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_center_actions")
PHOTO_EDITOR_ROOT = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_root")
PHOTO_EDITOR_TOP_ACTIONS = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_top_actions")
PHOTO_EDITOR_TOP_BAR = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_top_bar")
TAB_ADJUST = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_adjust")
TAB_BLUR = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_blur")
TAB_ENHANCE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_enhance")
TAB_EXPAND = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_expand")
TAB_FILTER = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_filter")
TAB_HSL = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_hsl")
TAB_PARTIAL = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_partial")
TAB_WHITE_BALANCE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_white_balance")
TV_TOOL_ADD = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_tool_add")
TEXTVIEW_AI_ENHANCE = (AppiumBy.XPATH, "//android.widget.TextView[@text='AI Enhance']")
TEXTVIEW_AI_EXPAND = (AppiumBy.XPATH, "//android.widget.TextView[@text='AI Expand']")
TEXTVIEW_ADJUST = (AppiumBy.XPATH, "//android.widget.TextView[@text='Adjust']")
TEXTVIEW_BLUR = (AppiumBy.XPATH, "//android.widget.TextView[@text='Blur']")
TEXTVIEW_FILTER = (AppiumBy.XPATH, "//android.widget.TextView[@text='Filter']")
TEXTVIEW_HSL = (AppiumBy.XPATH, "//android.widget.TextView[@text='HSL']")
TEXTVIEW_PARTIAL = (AppiumBy.XPATH, "//android.widget.TextView[@text='Partial']")
TEXTVIEW_W_B = (AppiumBy.XPATH, "//android.widget.TextView[@text='W/B']")
IB_REDO = (AppiumBy.ID, f"{APP_PACKAGE}:id/ib_redo")
IB_UNDO = (AppiumBy.ID, f"{APP_PACKAGE}:id/ib_undo")
TV_TAB_ENHANCE_ADS = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_tab_enhance_ads")
TV_TAB_EXPAND_ADS = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_tab_expand_ads")
TEXTVIEW_CROP = (AppiumBy.XPATH, "//android.widget.TextView[@text='Crop']")
IV_MAIN_TAB_RESHAPE_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_reshape_icon")
TAB_CLEANUP = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_cleanup")
TAB_CROP = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_crop")
TAB_RESHAPE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_reshape")
TEXTVIEW_CLEANUP = (AppiumBy.XPATH, "//android.widget.TextView[@text='Cleanup']")
TEXTVIEW_RESHAPE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Reshape']")
LL_PANEL_HEADER = (AppiumBy.ID, f"{APP_PACKAGE}:id/ll_panel_header")
PHOTO_EDITOR_PANEL_CONTAINER = (AppiumBy.ID, f"{APP_PACKAGE}:id/photo_editor_panel_container")
TV_PANEL_DONE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_panel_done")
TV_PANEL_TITLE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_panel_title")
TV_TAB_CLEANUP_ADS = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_tab_cleanup_ads")
IV_MAIN_TAB_TEXTURE_ICON = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_main_tab_texture_icon")
TAB_BRUSH = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_brush")
TAB_FRAME = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_frame")
TAB_TEXTURE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tab_texture")
TEXTVIEW_BRUSHES = (AppiumBy.XPATH, "//android.widget.TextView[@text='Brushes']")
TEXTVIEW_FRAME = (AppiumBy.XPATH, "//android.widget.TextView[@text='Frame']")
TEXTVIEW_TEXTURE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Texture']")
BTN_CANCEL = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_cancel")
BTN_DONE = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_done")
BTN_COMPARE = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_compare")
BTN_RESET = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_reset")
CV_PREVIEW_TOOL = (AppiumBy.ID, f"{APP_PACKAGE}:id/cv_preview_tool")
IV_PREVIEW_TOOL = (AppiumBy.ID, f"{APP_PACKAGE}:id/iv_preview_tool")
SW_PANEL_TOGGLE = (AppiumBy.ID, f"{APP_PACKAGE}:id/sw_panel_toggle")
BTN_REDO = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_redo")
BTN_UNDO = (AppiumBy.ID, f"{APP_PACKAGE}:id/btn_undo")
TV_COMPACT_LABEL = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_compact_label")
TV_COMPACT_VALUE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_compact_value")
TV_EMPTY_HINT = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_empty_hint")
TV_PANEL_RESTORE = (AppiumBy.ID, f"{APP_PACKAGE}:id/tv_panel_restore")
```

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_back` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_cancel` | `TextView` | Cancel | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_compare` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_done` | `TextView` | Done | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_layer` | `CardView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_redo` | `ImageView` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_reset` | `ImageView` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_save` | `TextView` | Save | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_undo` | `ImageView` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_photo_editor_tools` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_preview_tool` | `CardView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_bottom_content` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_main_tools_container` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_tool_add` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/hsv_main_tools` | `HorizontalScrollView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ib_compare` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ib_redo` | `ImageView` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ib_undo` | `ImageView` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_adjust_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_blur_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_filter_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_hsl_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_partial_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_reshape_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_texture_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_main_tab_white_balance_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_preview_tool` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_tool_add` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_add` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_main_tools` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_panel_header` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/meCanvas` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_bottom_container` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_canvas_container` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_center_actions` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_panel_container` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_root` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_top_actions` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_top_bar` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/sw_panel_toggle` | `Switch` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_adjust` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_blur` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_brush` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_cleanup` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_crop` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_enhance` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_expand` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_filter` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_frame` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_hsl` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_partial` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_reshape` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_texture` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tab_white_balance` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_compact_label` | `TextView` | Brightness |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_compact_value` | `TextView` | 0 |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_empty_hint` | `TextView` | Tap on the image to add a control point |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_panel_done` | `TextView` | Done | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_panel_restore` | `TextView` | Reset | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_panel_title` | `TextView` | Adjust |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_tab_cleanup_ads` | `TextView` | Ads | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_tab_enhance_ads` | `TextView` | Ads | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_tab_expand_ads` | `TextView` | Ads | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_tool_add` | `TextView` | Insert |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='AI Enhance']` | `TextView` | AI Enhance |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='AI Expand']` | `TextView` | AI Expand |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Adjust']` | `TextView` | Adjust |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Blur']` | `TextView` | Blur |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Brushes']` | `TextView` | Brushes |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Cleanup']` | `TextView` | Cleanup |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Crop']` | `TextView` | Crop |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Filter']` | `TextView` | Filter |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Frame']` | `TextView` | Frame |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='HSL']` | `TextView` | HSL |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Partial']` | `TextView` | Partial |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Reshape']` | `TextView` | Reshape |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Texture']` | `TextView` | Texture |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='W/B']` | `TextView` | W/B |  |

### Gallery Picker Base (`photo_picker`, `photo_picker_albums`)

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_arrow` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_gallery_item` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_gallery` | `GridView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_album` | `TextView` | Recent | clickable |

### Pro Feature Dialog (`editor_ai_enhance`, `editor_ai_expand`)

- **Ghi chú:** Cả `tab_enhance` và `tab_expand` đều mở cùng dialog `Pro Feature` / `Watch Ads`.
| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `android:id/button1` | `Button` | Watch Ads | clickable |
| `AppiumBy.ID` | `android:id/button2` | `Button` | Cancel | clickable |
| `AppiumBy.ID` | `android:id/message` | `TextView` | You are using a Pro feature. Watch an ad to unlock 3 uses fo |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/alertTitle` | `TextView` | Pro Feature |  |

## 4. Screen-specific Sections

### `home`

- **Activity:** `.activities.HomeActivity` | **Scrolls:** `14` | **Unique nodes:** `490` | **Locator riêng:** `71` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_primary_background` | `FrameLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_primary_remove` | `FrameLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/btn_start_editing` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_basic_tools` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_home_intro` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_cover` | `FrameLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_secondary_scroll_indicator` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_basic_tools` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_secondary_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_edit_video` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_frame_theme_section` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_home_feature_stack` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_primary_actions_section` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_secondary_actions_section` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_ai_creator` | `RecyclerView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_ai_filters` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_basic_tools` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_design` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_frame_theme` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_secondary_actions` | `GridView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_edit_videos` | `TextView` | Edit videos |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_try_now` | `TextView` | Try now |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_after' and @text='After']` | `TextView` | After |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ai_creator' and @text='AI creator']` | `TextView` | AI creator |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='AI Enhance']` | `TextView` | AI Enhance |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='AI Expand']` | `TextView` | AI Expand |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='AI Fill']` | `TextView` | AI Fill |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='AI Filters']` | `TextView` | AI Filters |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='AI Generate']` | `TextView` | AI Generate |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='AI tools']` | `TextView` | AI tools |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='Basic Edit']` | `TextView` | Basic Edit |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='Remove Background']` | `TextView` | Remove Background |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_basic_tools' and @text='Remove Objects']` | `TextView` | Remove Objects |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_before' and @text='Before']` | `TextView` | Before |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_frame_theme_title' and @text='Frame']` | `TextView` | Frame |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_badge' and @text='Hot']` | `TextView` | Hot |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_badge' and @text='New']` | `TextView` | New |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='AI Background']` | `TextView` | AI Background |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='AI Enhance']` | `TextView` | AI Enhance |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='AI Expand']` | `TextView` | AI Expand |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='AI Filters']` | `TextView` | AI Filters |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='AI Generate']` | `TextView` | AI Generate |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='AI Replace']` | `TextView` | AI Replace |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Adjust']` | `TextView` | Adjust |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Basic Edit']` | `TextView` | Basic Edit |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Blur']` | `TextView` | Blur |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Brushes']` | `TextView` | Brushes |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Collage']` | `TextView` | Collage |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Crop']` | `TextView` | Crop |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Design']` | `TextView` | Design |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Filter']` | `TextView` | Filter |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Frame']` | `TextView` | Frame |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='HSL']` | `TextView` | HSL |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Partial']` | `TextView` | Partial |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Reshape']` | `TextView` | Reshape |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Sticker']` | `TextView` | Sticker |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Text']` | `TextView` | Text |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_secondary_title' and @text='Texture']` | `TextView` | Texture |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_show_ai_filter' and @text='See All']` | `TextView` | See All | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_top_title' and @text='AI Filters']` | `TextView` | AI Filters |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_top_title' and @text='Enhance Quality']` | `TextView` | Enhance Quality |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_top_title' and @text='Remove Background']` | `TextView` | Remove Background |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_top_title' and @text='Remove Objects']` | `TextView` | Remove Objects |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='AI Filters']` | `TextView` | AI Filters |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Design']` | `TextView` | Design |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Hot']` | `TextView` | Hot |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Remove Background']` | `TextView` | Remove Background |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Remove Objects']` | `TextView` | Remove Objects |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Remove any unwanted content, enhance and transform videos']` | `TextView` | Remove any unwanted content, enhance and transform videos |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Start Editing']` | `TextView` | Start Editing |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Video Object Remover']` | `TextView` | Video Object Remover |  |

### `home_menu`

- **Activity:** `.activities.MenuActivity` | **Scrolls:** `0` | **Unique nodes:** `77` | **Locator riêng:** `28` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_subscriptions` | `CardView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_follow_facebook` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_follow_instagram` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_follow_tiktok` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_follow_youtube` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_banner_free` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_billing_help` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_feedback` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_privacy` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_rate` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_restore` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_share_android` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_share_ios` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_upgrade` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_subscriptions` | `TextView` | Remove ads & unlock premium features! |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_try` | `TextView` | Try now |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_upgrade` | `TextView` | Upgrade to Pro |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_version_name` | `TextView` | 3.3.15 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Connect with us']` | `TextView` | Connect with us |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Feedback']` | `TextView` | Feedback |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Help with billing']` | `TextView` | Help with billing |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Magic Eraser Pro']` | `TextView` | Magic Eraser Pro |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Menu']` | `TextView` | Menu |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Privacy Policy']` | `TextView` | Privacy Policy |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Rate Magic Eraser']` | `TextView` | Rate Magic Eraser |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Restore purchases']` | `TextView` | Restore purchases |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Share Android app']` | `TextView` | Share Android app |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Share iOS app']` | `TextView` | Share iOS app |  |

### `tab_template`

- **Activity:** `.activities.HomeActivity` | **Scrolls:** `4` | **Unique nodes:** `436` | **Locator riêng:** `9` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Birthday']` | `TextView` | Birthday |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Food']` | `TextView` | Food |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Interior']` | `TextView` | Interior |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Kids']` | `TextView` | Kids |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Magazine']` | `TextView` | Magazine |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Nature']` | `TextView` | Nature |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Sports']` | `TextView` | Sports |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Travel']` | `TextView` | Travel |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Wedding']` | `TextView` | Wedding |  |

### `tab_ai_filters`

- **Activity:** `.activities.HomeActivity` | **Scrolls:** `4` | **Unique nodes:** `650` | **Locator riêng:** `34` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_filter_group` | `RecyclerView` |  |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Abstract Expressionism']` | `TextView` | Abstract Expressionism |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Anime']` | `TextView` | Anime |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Art Nouveau']` | `TextView` | Art Nouveau |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Bubble Bobble']` | `TextView` | Bubble Bobble |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Comic']` | `TextView` | Comic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Cybernetic']` | `TextView` | Cybernetic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Cyberpunk Cityscape']` | `TextView` | Cyberpunk Cityscape |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Digital Art']` | `TextView` | Digital Art |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Dystopian']` | `TextView` | Dystopian |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Fantasy Art']` | `TextView` | Fantasy Art |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Fighting Game']` | `TextView` | Fighting Game |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Film Noir']` | `TextView` | Film Noir |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Futuristic']` | `TextView` | Futuristic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Game GTA']` | `TextView` | Game GTA |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Game Zelda']` | `TextView` | Game Zelda |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Graffiti']` | `TextView` | Graffiti |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Grunge']` | `TextView` | Grunge |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Line Art']` | `TextView` | Line Art |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Long Exposure']` | `TextView` | Long Exposure |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Neon Noir']` | `TextView` | Neon Noir |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Neon Punk']` | `TextView` | Neon Punk |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='RPG Fantasy Game']` | `TextView` | RPG Fantasy Game |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Retro Cyberpunk']` | `TextView` | Retro Cyberpunk |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Retro Game']` | `TextView` | Retro Game |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Street Fighter']` | `TextView` | Street Fighter |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Techwear Fashion']` | `TextView` | Techwear Fashion |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Texture']` | `TextView` | Texture |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_filter' and @text='Vaporwave']` | `TextView` | Vaporwave |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_group_name' and @text='Art']` | `TextView` | Art |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_group_name' and @text='Cyber']` | `TextView` | Cyber |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_group_name' and @text='Game']` | `TextView` | Game |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_group_name' and @text='Travel']` | `TextView` | Travel |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_group_name' and @text='Urban']` | `TextView` | Urban |  |

### `tab_ai_generate`

- **Activity:** `.activities.HomeActivity` | **Scrolls:** `3` | **Unique nodes:** `283` | **Locator riêng:** `44` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_advanced_options` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_prompt` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_resolutions` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_version` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_adjust_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_clear_prompt` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_expand_resolution` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_expand_settings` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_expand_version` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_history` | `ImageView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_resolution_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_version_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_action` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_generate_sticky` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_resolutions` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_settings` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_version` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_styles` | `GridView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_generate_sticky` | `TextView` | Generate |  |
| `AppiumBy.XPATH` | `//android.widget.EditText[@resource-id='com.duygiangdg.magiceraser:id/et_prompt' and @text='Describe what you want to see']` | `EditText` | Describe what you want to see | clickable, long-clickable, editable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_inspire_me' and @text='Inspire Me']` | `TextView` | Inspire Me | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_resolution_value' and @text='1024x1024']` | `TextView` | 1024x1024 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Adorable Kawaii']` | `TextView` | Adorable Kawaii |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Caricature']` | `TextView` | Caricature |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Colored Pencil Art']` | `TextView` | Colored Pencil Art |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Comic']` | `TextView` | Comic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Futuristic Retro Cyberpunk']` | `TextView` | Futuristic Retro Cyberpunk |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Manga']` | `TextView` | Manga |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Monochrome']` | `TextView` | Monochrome |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='None']` | `TextView` | None |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Papercraft Kirigami']` | `TextView` | Papercraft Kirigami |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Papercraft Paper Mache']` | `TextView` | Papercraft Paper Mache |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Pointillism']` | `TextView` | Pointillism |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Psychedelic']` | `TextView` | Psychedelic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Stained Glass']` | `TextView` | Stained Glass |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Sumi-e Symbolic']` | `TextView` | Sumi-e Symbolic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Surreal Painting']` | `TextView` | Surreal Painting |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Typography']` | `TextView` | Typography |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Van Gogh']` | `TextView` | Van Gogh |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_text' and @text='Watercolor']` | `TextView` | Watercolor |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_version_value' and @text='FLUX']` | `TextView` | FLUX |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Advanced Options']` | `TextView` | Advanced Options |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Resolutions']` | `TextView` | Resolutions |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Styles']` | `TextView` | Styles |  |

### `billing_paywall`

- **Activity:** `.activities.BillingActivity` | **Scrolls:** `0` | **Unique nodes:** `28` | **Locator riêng:** `14` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ib_close` | `ImageButton` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_bg_image` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_icon_1` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_icon_2` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_icon_3` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_icon_4` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_bottom` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_content` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/progressBar` | `ProgressBar` | 0.0 |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_action` | `TextView` | Subscribe Now |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_auto_renew` | `TextView` | Auto-renewable |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_description` | `TextView` | Premium users enjoy unlimited access to all features without | clickable, long-clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_text_title` | `TextView` | High Quality |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/vp_bg_images` | `ViewPager` |  |  |

### `photo_picker`

- **Activity:** `.activities.GalleryActivity` | **Scrolls:** `0` | **Unique nodes:** `18` | **Locator riêng:** `0` | **Dùng kèm:** Shared Components, Gallery Picker Base
- *(Không có locator riêng; toàn bộ đã nằm ở nhóm Shared / Shell phía trên.)*

### `photo_picker_albums`

- **Activity:** `.activities.GalleryActivity` | **Scrolls:** `0` | **Unique nodes:** `29` | **Locator riêng:** `4` | **Dùng kèm:** Shared Components, Gallery Picker Base

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_cover` | `ImageView` |  |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_count' and @text='1']` | `TextView` | 1 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Pictures']` | `TextView` | Pictures |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Recent']` | `TextView` | Recent |  |

### `system_photo_picker`

- **Activity:** `com.android.photopicker.MainActivity` | **Scrolls:** `0` | **Unique nodes:** `30` | **Locator riêng:** `8`

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ACCESSIBILITY_ID` | `Collections` | `View` | Collections | clickable |
| `AppiumBy.ACCESSIBILITY_ID` | `Drag handle` | `View` | Drag handle |  |
| `AppiumBy.ACCESSIBILITY_ID` | `Media grid` | `View` | Media grid |  |
| `AppiumBy.ACCESSIBILITY_ID` | `More` | `View` | More |  |
| `AppiumBy.ACCESSIBILITY_ID` | `Photo taken on Jan 2, 2027 10:01 AM` | `View` | Photo taken on Jan 2, 2027 10:01 AM |  |
| `AppiumBy.ACCESSIBILITY_ID` | `Photos` | `View` | Photos |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Account needed to see photos and videos']` | `TextView` | Account needed to see photos and videos |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Dismiss']` | `TextView` | Dismiss |  |

### `photo_editor_main`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `3` | **Unique nodes:** `120` | **Locator riêng:** `0` | **Dùng kèm:** Photo Editor Shell
- *(Không có locator riêng; toàn bộ đã nằm ở nhóm Shared / Shell phía trên.)*

### `editor_layers`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `100` | **Locator riêng:** `13` | **Dùng kèm:** Shared Components, Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_layer_panel` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_lock` | `FrameLayout` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_selection` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_visibility` | `FrameLayout` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_lock` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_selection` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_visibility` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_add_layer` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_buttons` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/panel_layer` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_layers` | `RecyclerView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_layer_name` | `TextView` | Primary Image |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Insert']` | `TextView` | Insert |  |

### `editor_insert`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `66` | **Locator riêng:** `24` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_root_group` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_content_group` | `CardView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_root` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_recent_image` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_thumb_1` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_thumb_2` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_thumb_3` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_thumb_4` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_top` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/nested_scroll_view` | `ScrollView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_recent_images` | `GridView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_sticker_items` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_all_sticker` | `TextView` | See All | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_done` | `TextView` | Done | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_gallery` | `TextView` | See All | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='AI Generate']` | `TextView` | AI Generate |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Add Item']` | `TextView` | Add Item |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Draw']` | `TextView` | Draw |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Image']` | `TextView` | Image |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Shape']` | `TextView` | Shape |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Sticker']` | `TextView` | Sticker |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_title' and @text='Text']` | `TextView` | Text |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Recent Images']` | `TextView` | Recent Images |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Sticker']` | `TextView` | Sticker |  |

### `editor_crop`

- **Activity:** `.activities.ImageCropActivity` | **Scrolls:** `0` | **Unique nodes:** `152` | **Locator riêng:** `18` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_ratio_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_source_placeholder` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/root_crop_ratio` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_ratios` | `RecyclerView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/seek_bar_rotation` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_rotation_value` | `TextView` | 0° |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='16:9']` | `TextView` | 16:9 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='1:1']` | `TextView` | 1:1 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='3:4']` | `TextView` | 3:4 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='4:3']` | `TextView` | 4:3 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='9:16']` | `TextView` | 9:16 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='FB Post']` | `TextView` | FB Post |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='Free']` | `TextView` | Free |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='Insta Post']` | `TextView` | Insta Post |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='Original']` | `TextView` | Original |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='Story']` | `TextView` | Story |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_ratio_label' and @text='X Post']` | `TextView` | X Post |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='0']` | `TextView` | 0 |  |

### `editor_cleanup`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `51` | **Locator riêng:** `27` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_tutor_1` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_deselect` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_detect` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/fl_lasso` | `FrameLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_brush_guide` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_deselect` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_detect` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_lasso` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_tutor_icon_1` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_brush_guide` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_deselect` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_detect` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_lasso` | `LinearLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_size` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_tutor_text_1` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/sb_brush_size` | `SeekBar` | 50.0 |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/sw_pro` | `Switch` | Enable Pro Remover | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_brush_guide` | `TextView` | Brush |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_deselect` | `TextView` | Deselect |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_detect` | `TextView` | Detect |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_lasso` | `TextView` | Lasso |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_save` | `TextView` | Done | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_title` | `TextView` | Cleanup |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_tutor_content_1` | `TextView` | Use the brush tool to manually highlight the object you wish |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_tutor_title_1` | `TextView` | Choose Brush |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tx_brush_size` | `TextView` | 50% |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/vw_overlay_tutor` | `View` |  | clickable |

### `editor_reshape`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `84` | **Locator riêng:** `4` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/frame_template_loading_overlay` | `FrameLayout` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_frame_template_loading_subtitle` | `TextView` | Almost ready |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_frame_template_loading_title` | `TextView` | Preparing editor |  |
| `AppiumBy.XPATH` | `//android.widget.ProgressBar[@text='0.0']` | `ProgressBar` | 0.0 |  |

### `editor_adjust`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `148` | **Locator riêng:** `15` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_image_adjust_panel` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_outline_tool_icon` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_adjust_controls` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_adjust_items` | `RecyclerView` |  | scrollable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Brightness']` | `TextView` | Brightness |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Contrast']` | `TextView` | Contrast |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Exposure']` | `TextView` | Exposure |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Fade']` | `TextView` | Fade |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Grain']` | `TextView` | Grain |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Highlight']` | `TextView` | Highlight |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Saturation']` | `TextView` | Saturation |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Shadow']` | `TextView` | Shadow |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Sharpen']` | `TextView` | Sharpen |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Temperature']` | `TextView` | Temperature |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_outline_tool_label' and @text='Tint']` | `TextView` | Tint |  |

### `editor_partial`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `94` | **Locator riêng:** `0` | **Dùng kèm:** Photo Editor Shell
- *(Không có locator riêng; toàn bộ đã nằm ở nhóm Shared / Shell phía trên.)*

### `editor_hsl`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `120` | **Locator riêng:** `7` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_color_bands` | `RecyclerView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_h` | `TextView` | 0 |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_l` | `TextView` | 0 |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_s` | `TextView` | 0 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='H']` | `TextView` | H |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='L']` | `TextView` | L |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='S']` | `TextView` | S |  |

### `editor_wb`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `100` | **Locator riêng:** `3` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_compact_label' and @text='Temperature']` | `TextView` | Temperature |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_compact_label' and @text='Tint']` | `TextView` | Tint |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_compact_value' and @text='0']` | `TextView` | 0 |  |

### `editor_filter`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `140` | **Locator riêng:** `12` | **Dùng kèm:** Shared Components, Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_image_filter_panel` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/view_filter_disabled_overlay` | `View` |  | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='35mm Portrait']` | `TextView` | 35mm Portrait |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Agfa Optima']` | `TextView` | Agfa Optima |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Agfa Ultra 100']` | `TextView` | Agfa Ultra 100 |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Classic Chrome']` | `TextView` | Classic Chrome |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Classic Film']` | `TextView` | Classic Film |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Elite Chrome']` | `TextView` | Elite Chrome |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='FUJ Film']` | `TextView` | FUJ Film |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Fuji Astia']` | `TextView` | Fuji Astia |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Fuji Film']` | `TextView` | Fuji Film |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Gold 200']` | `TextView` | Gold 200 |  |

### `editor_blur`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `124` | **Locator riêng:** `10` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_image_blur_panel` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_blur_controls` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_blur_type` | `RecyclerView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/view_blur_disabled_overlay` | `View` |  | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Bokeh']` | `TextView` | Bokeh |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Box']` | `TextView` | Box |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Gaussian']` | `TextView` | Gaussian |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Motion']` | `TextView` | Motion |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Pixel']` | `TextView` | Pixel |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Zoom']` | `TextView` | Zoom |  |

### `editor_texture`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `114` | **Locator riêng:** `8` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_image_texture_panel` | `ViewGroup` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_textures` | `RecyclerView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/view_texture_disabled_overlay` | `View` |  | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Dots']` | `TextView` | Dots |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Hatch']` | `TextView` | Hatch |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Lines']` | `TextView` | Lines |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Noise']` | `TextView` | Noise |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_preview_tool' and @text='Posterize']` | `TextView` | Posterize |  |

### `editor_frame`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `153` | **Locator riêng:** `4` | **Dùng kèm:** Shared Components, Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/panel_frame` | `ViewGroup` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/photo_editor_frame_panel_root` | `ViewGroup` |  | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Basic']` | `TextView` | Basic |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@resource-id='com.duygiangdg.magiceraser:id/tv_template_group_name' and @text='Multiple Frames']` | `TextView` | Multiple Frames |  |

### `editor_brush`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `218` | **Locator riêng:** `14` | **Dùng kèm:** Photo Editor Shell

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cl_brush_panel_view` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_brush_eraser` | `CardView` |  | clickable, disabled |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_brush_outline` | `CardView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_brush_pen` | `CardView` |  | clickable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/cv_color_outline` | `CardView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_brush_eraser` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_brush_pen` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_brush_thumbnail` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/iv_color` | `ImageView` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/ll_brush_tool_row` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/panel_brush` | `LinearLayout` |  |  |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_brush_list` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/rv_colors` | `RecyclerView` |  | scrollable |
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_brush_size_label` | `TextView` | Size |  |

### `editor_exit_dialog`

- **Activity:** `.activities.PhotoEditorActivity` | **Scrolls:** `0` | **Unique nodes:** `11` | **Locator riêng:** `3` | **Dùng kèm:** Shared Components

| By | Value | Class | Text / Desc | Attrs |
|---|---|---|---|---|
| `AppiumBy.ID` | `com.duygiangdg.magiceraser:id/tv_yes` | `TextView` | YES | clickable |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Are you sure you want to go back?']` | `TextView` | Are you sure you want to go back? |  |
| `AppiumBy.XPATH` | `//android.widget.TextView[@text='Discard Changes?']` | `TextView` | Discard Changes? |  |

## 5. Unreachable / Skipped Screens

| Màn hình / Luồng | Lý do |
|---|---|
| `editor_brush_image_panel` | view_image_panel did not appear after brush stroke + Done |
| `billing_paywall` (thao tác mua gói) | Đã chụp UI màn paywall, bỏ qua thanh toán/đăng ký. |
| `editor_ai_enhance`, `editor_ai_expand` (xử lý AI) | Mở dialog `Pro Feature` / `Watch Ads` (đã chụp XML, bỏ qua quảng cáo/mua Pro). |
| `editor_save` / export cuối | Bỏ qua thao tác ghi/xuất file. |
| `home_menu` → `Restore purchases` / `Share` / `Help with billing` | Bỏ qua thanh toán/rời app. |

