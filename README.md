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
├── .gitignore
├── AGENTS.md
├── README.md
├── config/
│   └── config.yaml
├── conftest.py
├── pytest.ini
├── requirements.txt
├── components/
│   ├── base_component.py
│   ├── shared_locators.py
│   ├── gallery_picker_locators.py
│   ├── pro_feature_dialog_locators.py
│   └── panels/
│       ├── panel.py
│       ├── brush_panel/
│       │   ├── brush_panel.py
│       │   └── brush_panel_locators.py
│       └── brush_image_panel/
│           ├── brush_image_panel.py
│           └── brush_image_panel_locators.py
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
├── docs/
│   ├── PROJECT_CONTEXT.md
│   ├── LOCATORS_CATALOG.md
│   └── TEST_CASES.md
├── pages/
│   ├── billing_paywall/
│   │   └── billing_paywall_locators.py
│   ├── photo_editor_page.py
│   ├── home_page/
│   │   ├── home_page.py
│   │   └── home_page_locators.py
│   ├── onboarding_page/
│   │   ├── onboarding_page.py
│   │   └── onboarding_page_locators.py
│   └── photo_editor_page/
│       ├── photo_edito_page_locators.py
│       └── photo_editor_page.py
├── reports/
├── resources/
│   └── apps/
│       └── BSVba_3.3.15_382_202608241527.apk
└── tests/
    ├── test_config.py
    ├── test_device_connection.py
    ├── test_onboarding.py
    ├── test_resource.py
    ├── test_smoke.py
    └── test_wait.py
```

- `components/` ở root được giữ nguyên vị trí.
- `resources/` ở root được giữ nguyên vị trí và vẫn chứa APK.
- `PhotoEditorMainPanel` được giữ nguyên trong `pages/photo_editor_page/photo_editor_page.py`.

## Cài đặt & Chạy test

- Cài đặt: `pip install -r requirements.txt`
- Chạy test giữ lịch sử Allure: `pytest`
- Chạy test và xóa lịch sử Allure cũ: `pytest --clean-alluredir`
- Xem báo cáo Allure: `allure serve -p 5055 reports/allure-results` hoặc `allure open reports/allure-report`
- Tắt tự động generate/mở báo cáo Allure (CI / AI agent): `ALLURE_AUTO_OPEN=0 pytest`
- Không mở trực tiếp `reports/allure-report/index.html` bằng `file://`; trình duyệt chặn fetch/CORS và có thể báo `500 / NetworkError`. Dùng `allure serve -p 5055 reports/allure-results` hoặc `allure open reports/allure-report`.
- Xóa sạch kết quả Allure: `rm -rf reports/allure-results/`
- Tiến độ, quy ước làm việc và tồn đọng cho AI agent: xem `AGENTS.md`.
- Context tổng quan dự án: xem `docs/PROJECT_CONTEXT.md`.
- Danh mục locator theo nhóm/màn hình: xem `docs/LOCATORS_CATALOG.md`.
- Danh sách và trạng thái test case: xem `docs/TEST_CASES.md`.
