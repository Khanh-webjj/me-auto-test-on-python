# Project Context — `meAutoTestOnPy`

Tài liệu này tổng hợp toàn bộ hiểu biết thực tế về kiến trúc, luồng ứng dụng, trạng thái mã nguồn, dữ liệu UI và các ràng buộc kỹ thuật của dự án tính đến commit `c45d694`.

---

## 1. Mục tiêu & Phạm vi

- **Mục tiêu:** Tự động hóa kiểm thử (E2E mobile + unit test hạ tầng) cho ứng dụng **Magic Eraser** (`com.duygiangdg.magiceraser`).
- **APK đang dùng:** `resources/apps/BSVba_3.3.15_382_202608241527.apk`.
- **Nền tảng:**
  - **Android (UiAutomator2):** Đang triển khai và có test E2E chạy thực tế.
  - **iOS (XCUITest):** Đã dựng khung routing ở `core/`, chưa có cấu hình thiết bị/bundle ID/signing keys và chưa có test iOS.
- **Công nghệ chính:** Python, `pytest==9.1.1`, `Appium-Python-Client==6.0.7`, `selenium==4.49.0`, `PyYAML==6.0.3`, `allure-pytest==2.17.0`.

---

## 2. Kiến trúc hệ thống

Áp dụng mô hình **Page Object Model (POM)** kết hợp **platform router** ở `core/`:

```mermaid
flowchart TD
    Tests["tests/ (unit & E2E)"] --> Conftest["conftest.py (fixture driver, Allure hook)"]
    Tests --> Pages["pages/ (Onboarding, Home, Photo Editor)"]
    Pages --> BasePage["core/base_page.py"]
    Pages --> Components["components/ (BaseComponent, Panel, Brush)"]
    BasePage --> Wait["core/util/wait.py"]
    BasePage --> Gesture["core/util/gesture.py (router)"]
    Components --> Wait
    Components --> Gesture
    Gesture --> W3C["core/util/w3c_gesture.py (W3C Actions)"]
    Conftest --> AppiumDriver["core/driver/appium_driver.py"]
    AppiumDriver --> Caps["core/driver/capabilities.py (router)"]
    Caps --> AndroidCaps["android_capabilities.py"]
    Caps --> IOSCaps["ios_capabilities.py"]
    AndroidCaps --> Config["core/util/config.py (config.yaml)"]
    AndroidCaps --> Resource["core/util/resource.py (resources/)"]
    IOSCaps --> Config
```

### Từng lớp trong codebase

- **`config/config.yaml` & `core/util/config.py`:**
  - Server `http://127.0.0.1:4723`, `platform: "android"`.
  - `timeouts`: `implicit=10`, `explicit=10`, `poll_frequency=0.5`.
  - `Config` validate kiểu dữ liệu (timeout `int|float` không nhận `bool`, flag là `bool`, `server_url`/`platform`/platform name là `str` không rỗng).
- **`core/driver/`:**
  - `android_capabilities.py`: chọn `udid` từ config hoặc thiết bị `device` đầu tiên trong `adb devices`; ép `language=en`, `locale=US`; kiểm tra app bằng `adb -s <udid> shell pm path <app_package>` (đã cài thì bỏ capability `app`, chưa cài thì lấy APK qua `ResourceManager`).
  - `ios_capabilities.py`: tạo `XCUITestOptions` từ các key `ios.*` (chỉ gán khi có giá trị).
  - `capabilities.py`: router `_PLATFORM_OPTIONS` chọn builder Android/iOS (đã bỏ hàm `get_ios_options()` trùng tên).
  - `appium_driver.py`: `create_driver()` tạo session và gọi `driver.implicitly_wait(config.implicit_wait)`.
  - `driver_factory.py`: quản lý singleton theo `threading.local()`, tái sử dụng `create_driver()`.
- **`core/util/`:**
  - `gesture.py`: route theo `driver.capabilities["platformName"]` sang `AndroidGesture`/`IOSGesture`, cùng kế thừa `W3CGesture` dùng `PointerInput`/`ActionChains` (không dùng `TouchAction`/`MultiAction`).
  - `wait.py`: dùng `explicit_wait` và `poll_frequency` từ `Config`.
  - `resource.py`: resolve đường dẫn dưới `resources/apps/` và `resources/images/`.
- **`core/base_page.py` & `components/`:**
  - `BasePage.long_press()` đã chuyển sang dùng `Gesture(self.driver).long_press_component(...)` (tham số `duration` tính theo giây, đổi sang ms).
  - `BaseComponent.long_press()` dùng `Gesture` (`duration` tính theo ms).
  - `Panel` (`components/panels/panel.py`) là ABC yêu cầu implement `check_active(...)`.
- **`pages/`:**
  - `onboarding_page/`: hoàn chỉnh, bám `root`, `tv_onboard_continue`, `tv_feature_title`, `tv_feature_desc`.
  - `home_page/`: đã có locator cho header, 3 nút chính, `rv_secondary_actions`, banners, bottom tabs; `is_displayed()` đã bỏ tự chụp `onboarding_home_fail.png` (chỉ in tóm tắt UI khi timeout).
  - `photo_editor_page/` & `pages/photo_editor_page.py`: đang dang dở, tồn tại song song file module và package.
- **`conftest.py` & Allure (Giai đoạn 1):**
  - `pytest.ini`: `addopts = -v --alluredir=reports/allure-results` (giữ lịch sử).
  - Fixture `driver`: gọi `create_driver()` và `driver.quit()`.
  - Hook fail: lưu PNG vào `reports/screenshots/` và attach vào Allure (không attach `page_source`).
  - `pytest_sessionfinish`: tự chạy `allure generate` + `allure open` (skip khi `ALLURE_AUTO_OPEN` là `0/false/no/off`, `--collect-only`, thiếu `*-result.json`, hoặc thiếu `allure`/`java`).

---

## 3. Luồng ứng dụng thực tế (Android)

Quan sát trực tiếp qua phiên Appium (`emulator-5554`, `Pixel_10_Pro_Fold`, Android `17` / API `37`, `2076x2152`, density `390`):

1. **Launch activity:** `com.duygiangdg.magiceraser.activities.MainActivity` (trong `config/config.yaml`, `android.app_activity` hiện vẫn để rỗng).
2. **`OnboardActivity` (4 màn):**
   - Màn 1: `Easy Remove Object`
   - Màn 2: `Enhance Quality`
   - Màn 3: `Remove Background`
   - Màn 4: `AI Filter`
3. **`HomeActivity` → `BillingActivity`:** Sau khi bấm Continue ở màn Onboarding thứ 4, app vào `HomeActivity` rồi **tự mở popup paywall `BillingActivity` đè lên**. Đóng popup sẽ quay lại `HomeActivity` (`sv_fragment`).
4. **Dữ liệu XML UI & Locator Catalog (đã thu thập):**
   - Đã xuất **`31` file XML** tại `reports/xml_snapshots/` (gitignored; màn cuộn đã gộp/loại trùng bằng W3C `Gesture.scroll_inside_element` theo `resource-id` + `class` + `text` + `content-desc` + `bounds`), gồm:
     - `onboarding_1..4.xml`, `billing_paywall.xml`
     - `home.xml` (`14` lần cuộn: `4` dọc + `10` ngang `rv_secondary_actions`; ngoài ra còn bản dọc `reports/home_full_hierarchy.xml`, `219,486` bytes, `319` node duy nhất)
     - `home_menu.xml` (`.activities.MenuActivity`)
     - `tab_template.xml` (`4` cuộn), `tab_ai_filters.xml` (`4` cuộn), `tab_ai_generate.xml` (`3` cuộn)
     - `photo_picker.xml` (`.activities.GalleryActivity`), `photo_picker_albums.xml`, `system_photo_picker.xml` (`com.android.photopicker.MainActivity`)
     - `photo_editor_main.xml` (`.activities.PhotoEditorActivity`, `3` cuộn ngang `hsv_main_tools`)
     - Sub-panel & dialog editor: `editor_layers`, `editor_insert`, `editor_crop` (`.activities.ImageCropActivity`), `editor_cleanup`, `editor_reshape`, `editor_ai_enhance` & `editor_ai_expand` (dialog `Pro Feature` / `Watch Ads`), `editor_adjust`, `editor_partial`, `editor_hsl`, `editor_wb`, `editor_filter`, `editor_blur`, `editor_texture`, `editor_frame`, `editor_brush`, `editor_exit_dialog` (`Discard Changes?`).
   - Đã tổng hợp và phân nhóm vào [LOCATORS_CATALOG.md](file:///g:/code/GIT/me-auto-test-on-python/docs/LOCATORS_CATALOG.md) (`82,058` bytes, `894` dòng, **`514` locator duy nhất**, `0` thiếu/trùng):
     - `44` Shared Components đa luồng (tuple độc lập `(AppiumBy.*, value)`)
     - `10` Onboarding Template (`onboarding_1..4` + bảng text khác biệt)
     - `78` Photo Editor Shell (`PhotoEditorMainPanel`)
     - `4` Gallery Picker Base (`photo_picker*`)
     - `4` Pro Feature Dialog (`editor_ai_enhance` / `editor_ai_expand`)
     - `374` Screen-specific.
   - Phát hiện UI quan trọng khi điều hướng:
     - Trên `GalleryActivity`, `iv_gallery_item[0]` là ô Camera (`CaptureActivity`), `[1]` mở Android System Photo Picker (`com.android.photopicker.MainActivity`, chọn ảnh rồi bấm `Done`), `[2]` là ảnh cục bộ.
     - Trên `PhotoEditorActivity`, `panel_layer` là overlay không khóa nền (`cl_photo_editor_tools` vẫn nằm trong DOM bên dưới); nút clickable mở `Insert` là `ll_add` (không phải `fl_tool_add`).
     - `driver.page_source` của UiAutomator2 dùng tên class Android làm tên thẻ (VD: `android.widget.FrameLayout`), khác với `uiautomator dump` dùng thẻ `<node>`.

---

## 4. Trạng thái Test & Git

- **Test hiện có (`docs/TEST_CASES.md`):** `5` Unit (`test_config`, `test_resource`, `test_smoke`, 2 test trong `test_wait`) + `2` E2E Android (`test_device_connection`, `test_onboarding` — đều dùng fixture `driver` từ `conftest.py`). `2` test case đang `Draft`: `TC-HOME-001`, `TC-PHOTO-EDITOR-001`.
- **Git & `.gitignore`:**
  - `.gitignore` bỏ qua: `reports/`, `__pycache__/`, `*.py[cod]`, `.pytest_cache/`.
  - `HEAD` hiện tại: `c45d694` (`docs: add grouped LOCATORS_CATALOG and link from README/AGENTS`).
  - `docs/LOCATORS_CATALOG.md` đã được track trên Git; `docs/PROJECT_CONTEXT.md` là file mới (untracked nếu chưa commit).
  - Lịch sử gần nhất theo chuẩn Conventional Commits: đã tách rõ `docs:`, `fix:`, `refactor:`, `chore:`.

---

## 5. Điểm nghẽn & Lỗi đã biết

1. **Màn/luồng chưa thu thập XML:**
   - Đã có `31` XML snapshots tại `reports/xml_snapshots/` và `docs/LOCATORS_CATALOG.md`.
   - Còn thiếu `editor_brush_image_panel` (`view_image_panel` chưa xuất hiện sau khi vẽ 1 nét ngắn trên `meCanvas` và bấm `Done`).
   - Chủ động bỏ qua: hành động mua gói (`BillingActivity`), xem quảng cáo `Pro Feature` (`editor_ai_enhance` / `editor_ai_expand`), save/export cuối, `Restore purchases` / `Share` / `Help with billing` (`home_menu`).
2. **Code `Photo Editor` & `Brush` panels còn lỗi/dang dở:**
   - `components/panels/brush_panel/brush_panel.py` đang rỗng nhưng bị `pages/photo_editor_page.py` import (`BrushMainPanel`).
   - `components/panels/brush_image_panel/brush_image_panel.py` import nhầm `brush_panel_locators` và chưa implement `check_active`.
   - `components/panels/brush_image_panel/brush_image_panel_locators.py` typo `AJUST_BUTTON_ID` (khai báo là `ADJUST_BUTTON_ID`).
   - `pages/photo_editor_page/photo_editor_page.py`: `PhotoEditorMainPanel` chưa implement `check_active`; `long_press_compare_button()` gọi `super().find_element(...)` (không tồn tại) và truyền element vào `super().long_press(...)`; `scroll_to_button()` gọi sai tên `horizontal_scroll_view()`, thiếu `*` unpack locator và dùng `self.gesture` chưa khởi tạo.
   - `pages/photo_editor_page/photo_edito_page_locators.py`: `insert_button()` trả `AppiumBy.XPATH` cho resource ID; thiếu `@staticmethod` cho `CANVAS_ID`, `BACK_BUTTON_ID`, `UNDO_BUTTON_ID`, `REDO_BUTTON_ID`, `COMPARE_BUTTON_ID`, `SAVE_BUTTON_ID`.
   - Tồn tại song song `pages/photo_editor_page.py` và package `pages/photo_editor_page/`.
3. **Cấu hình & môi trường:**
   - `android.udid` rỗng (rủi ro chọn nhầm thiết bị nếu có nhiều device/emulator).
   - `android.app_activity` rỗng (đã quan sát được `com.duygiangdg.magiceraser.activities.MainActivity`).
   - `ios.bundle_id`, `ios.udid`, signing keys đang rỗng.
   - Popup `BillingActivity` sau Onboarding màn 4 chưa được xử lý rõ trong `test_onboarding.py`/page object.
   - Môi trường chạy local cần có `ANDROID_HOME`/`ANDROID_SDK_ROOT` khi khởi động Appium server; với **Appium 3.x** + **Appium Inspector**, cần `--allow-insecure=*:session_discovery` nếu muốn dùng tab **Attach to Session...** (`GET /appium/sessions`).

---

## 6. Ràng buộc & Quy ước bắt buộc (`AGENTS.md`)

- Dùng `pytest` + Appium theo mô hình POM.
- Gesture Android/iOS chỉ dùng W3C Actions (`PointerInput`/`ActionChains`); cấm `TouchAction`/`MultiAction`.
- Logic/capabilities tách theo platform trong `core/`; giữ `components/` và `resources/` ở root.
- Giữ `PhotoEditorMainPanel` trong `pages/photo_editor_page/photo_editor_page.py`.
- Không tự ý đổi `timeouts.implicit` về `0` (giữ `10`; cẩn thận cộng dồn với check negative/invisibility).
- Không tự ý đổi tên typo `pages/photo_editor_page/photo_edito_page_locators.py` trừ khi có yêu cầu rõ ràng.
- Chạy test không tự mở trình duyệt bằng `ALLURE_AUTO_OPEN=0 pytest`; không mở Allure static report bằng `file://`.
- Khi đổi cấu trúc file/thư mục phải cập nhật `## Cấu trúc dự án` trong `README.md`.
- Commit/push dùng Conventional Commits (title + gạch đầu dòng body).
- Tra cứu locator tại `docs/LOCATORS_CATALOG.md` (chỉ đọc đúng section màn hình cần sửa để tiết kiệm token).

---

## 7. Hướng đi tiếp theo (ngắn gọn)

1. **Đối chiếu `docs/LOCATORS_CATALOG.md` & sửa POM:** Hoàn thiện `PhotoEditorPage` / `PhotoEditorMainPanel` (đổi `Insert` sang `ll_add`, xử lý overlay `panel_layer`), `BrushMainPanel` (`brush_panel` & `brush_image_panel`), xử lý popup `BillingActivity`, dọn trùng `pages/photo_editor_page.py`, và bổ sung XML `editor_brush_image_panel` nếu cần.
2. **Mở rộng E2E & Allure:** Hiện thực hóa `TC-HOME-001`, `TC-PHOTO-EDITOR-001` (chuẩn bị ảnh mẫu nếu cần), cập nhật `docs/TEST_CASES.md`, gắn `@allure.feature` / `@allure.step`.
3. **Cố định cấu hình & mở rộng iOS:** Chọn `android.udid` rõ ràng (hoặc CLI/env), điền `android.app_activity` nếu cần; bổ sung cấu hình & XML/accessibility dump iOS khi có thiết bị thật.
