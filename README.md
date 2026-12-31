# meAutoTestOnPy

## Tổng quan

- Dự án kiểm thử tự động bằng pytest và Appium.
- Áp dụng mô hình Page Object Model (POM) cho page/component.
- Gesture dùng W3C Actions với `PointerInput`/`ActionChains`; không dùng `TouchAction`/`MultiAction`.
- Driver/capabilities hỗ trợ Android (UiAutomator2) và iOS (XCUITest) qua platform router.
- Không thêm thư viện mới cho hỗ trợ iOS; Appium-Python-Client hiện có `XCUITestOptions`.

## Cấu trúc dự án

```text
.
├── config/
│   └── config.yaml
├── conftest.py
├── pytest.ini
├── requirements.txt
├── components/
│   ├── base_component.py
│   └── panels/
│       ├── brush_panel/
│       └── brush_image_panel/
├── core/
│   ├── base_page.py
│   ├── driver/
│   │   ├── appium_driver.py
│   │   ├── capabilities.py
│   │   ├── driver_factory.py
│   │   ├── android_capabilities.py
│   │   └── ios_capabilities.py
│   └── util/
│       ├── config.py
│       ├── gesture.py
│       ├── android_gesture.py
│       ├── ios_gesture.py
│       ├── w3c_gesture.py
│       ├── resource.py
│       └── wait.py
├── pages/
│   ├── photo_editor_page.py
│   ├── home_page/
│   ├── onboarding_page/
│   └── photo_editor_page/
│       └── photo_editor_page.py  # PhotoEditorMainPanel (giữ nguyên)
├── reports/
│   ├── screenshots/
│   └── html_report/
├── resources/
│   └── apps/
└── tests/
```

- `components/` ở root được giữ nguyên vị trí.
- `resources/` ở root được giữ nguyên vị trí và vẫn chứa APK.
- `PhotoEditorMainPanel` được giữ nguyên trong `pages/photo_editor_page/photo_editor_page.py`.

## Trạng thái & Vấn đề

| File | Vai trò | Vấn đề / TODO |
|---|---|---|
| `core/util/config.py` | Đọc cấu hình và property Config | `timeouts.implicit` chưa có property; `Config.get()` chưa validate type; `platform`/optional `udid`/`app_activity` đã có. |
| `config/config.yaml` | Cấu hình Appium/Android/iOS | `timeouts.implicit` chưa map property; `android.udid`/`app_activity` rỗng; `ios.bundle_id`/`ios.udid`/signing keys rỗng. |
| `core/driver/driver_factory.py` | Tạo/quản lý driver theo thread | `getattr(config, "implicit_wait", 10)` nhưng Config không có `implicit_wait`; cần map hoặc bỏ fallback. |
| `core/driver/android_capabilities.py` | Tạo Android UiAutomator2 options | Đã check app bằng ADB trước session; app đã cài thì bỏ `app`, chưa cài thì truyền APK từ `ResourceManager`; set `en`/`US`. |
| `core/driver/ios_capabilities.py` | Tạo iOS XCUITest options | `ios.bundle_id`, `ios.udid`, signing keys đang rỗng; cần điền khi chạy iOS thật. |
| `pages/photo_editor_page/photo_edito_page_locators.py` | Locator PhotoEditorPage | Tên file còn typo `photo_edito_page_locators.py`. |
| `pages/onboarding_page/onboarding_page.py` | Page Object onboarding | Đã sửa `feature_title()`, typo `feature_discribe`, assertion `()`; thêm wait title thay đổi và optional không wait cho tap cuối. |
| `tests/test_onboarding.py` | Test onboarding flow | Đã thêm tap Continue lần 4 sau xác nhận screen 4; tổng 4 lần tap; pass cuối cùng trên `emulator-5554` (1 passed in 18.84s). |
| `pages/home_page/home_page.py` | Page Object Home | `is_displayed()` chờ root tối thiểu 5s; timeout lưu screenshot và targeted UI summary. |
| `tests/test_device_connection.py` | Test kết nối Appium | Đã pass trên `emulator-5554` sau auto-check app. |
| `pytest.ini` | Cấu hình pytest/Allure | `addopts` có `--alluredir=reports/allure-results`; không dùng `--clean-alluredir`, nên lịch sử kết quả được giữ. |
| `conftest.py` | Fixture driver và Allure failure hook | Khi phase `call` fail và có driver active, hook lưu screenshot PNG vào `reports/screenshots/` và attach `screenshot` PNG vào Allure; không attach `page_source`. |
| `requirements.txt` | Dependencies Python | Đã thêm `allure-pytest==2.17.0` và `allure-python-commons==2.17.0`. |
| `.gitignore` | Ignore file tạo ra | `reports/` đã được ignore toàn bộ. |
| Allure CLI / Java | Xem báo cáo Allure | Máy hiện có Allure CLI `2.43.0` và Java `25.0.1`; đã kiểm tra sẵn sàng cho `allure serve`. |

## Handover / Phiên tiếp theo

- Khi có nhiều emulator, set `android.udid` rõ ràng; nếu rỗng hệ thống chọn device đầu tiên trạng thái `device`.
- Xác nhận APK `BSVba_3.3.15_382_202608241527.apk` đúng package/activity trước khi dùng production; app chưa cài sẽ được Appium cài qua capability `app`.
- Nếu Appium không resolve activity, điền `android.app_activity` hoặc `appium:appActivity` thực tế.
- Điền `ios.bundle_id`, `ios.udid`, signing keys khi chạy iOS thật.
- Map `timeouts.implicit`, validate type Config, và xem xét đổi tên `photo_edito_page_locators.py`.
- Cân nhắc Giai đoạn 2: gắn `@allure.feature`/`@allure.step` vào tests/pages/components nếu cần phân loại/step report chi tiết.

## Cài đặt & Chạy test

- Cài đặt: `pip install -r requirements.txt`
- Chạy test giữ lịch sử Allure: `pytest`
- Chạy test và xóa lịch sử Allure cũ: `pytest --clean-alluredir`
- Xem báo cáo Allure: `allure serve reports/allure-results`
- Xóa sạch kết quả Allure: `rm -rf reports/allure-results/`
