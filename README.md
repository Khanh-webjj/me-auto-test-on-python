# meAutoTestOnPy

## Tổng quan

- Dự án kiểm thử tự động bằng pytest và Appium.
- Áp dụng mô hình Page Object Model (POM) cho page/component.
- Gesture dùng W3C Actions với `PointerInput`/`ActionChains`; không dùng `TouchAction`/`MultiAction`.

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
│   │   └── driver_factory.py
│   └── util/
│       ├── config.py
│       ├── gesture.py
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
| `core/util/config.py` | Đọc và truy cập cấu hình từ `config.yaml` | Không có property cho `timeouts.implicit`; key hiện chỉ truy cập được qua `get("timeouts", "implicit")`. |
| `config/config.yaml` | Cấu hình Appium, Android và timeout | Có `timeouts.implicit`, nhưng `Config` chưa map key này thành property. |
| `core/driver/driver_factory.py` | Tạo và quản lý driver theo thread | Dùng `config.platform`, nhưng `Config` không có property `platform`; dùng `getattr(config, "implicit_wait", 10)`, nhưng `Config` không có property `implicit_wait`. |
| `core/util/config.py` | Đọc và truy cập cấu hình | `Config.get()` không validate kiểu dữ liệu; các type trong YAML chưa được kiểm tra tường minh. |
| `config.yaml` → `config/config.yaml` | Dời file cấu hình vào folder config | Hoàn tất; `CONFIG_PATH` đã cập nhật thành `PROJECT_ROOT / "config" / "config.yaml"`. |
| `pages/base_page.py` → `core/base_page.py` | Dời BasePage vào core | Hoàn tất; 3 import Page Object đã đổi sang `from core.base_page import BasePage`. |
| `pages/onboarding_page/onboarding_page_locators.py` | Import Config cho app package | Hoàn tất; import lỗi `from config.config import Config` đã đổi sang `from core.util.config import Config`. |
| `pages/photo_editor_page/photo_edito_page_locators.py` | Locator của PhotoEditorPage | Tồn đọng: tên file có typo `photo_edito_page_locators.py`; chưa dời/sửa trong đợt này. |
| `tests/test_device_connection.py`, `tests/test_onboarding.py` | Test kết nối Appium và onboarding flow | Cần Appium server + thiết bị thật để verify; phiên này full pytest chạy được 5/7, 2 test này fail vì connection refused tại `127.0.0.1:4723`. |

## Handover / Phiên tiếp theo

- Sau `git pull`, kiểm tra `config/config.yaml` tồn tại và `core/util/config.py` dùng đúng `CONFIG_PATH`.
- Chạy compile/import check cho các import `core.base_page` và `core.util.config`.
- Khởi động Appium server và chuẩn bị thiết bị thật, sau đó chạy lại `test_device_connection.py` và `test_onboarding.py`.
- Xem xét typo `photo_edito_page_locators.py` nếu muốn đổi tên trong phiên tiếp theo.

## Cài đặt & Chạy test

- Cài đặt: `[TBD]`
- Chạy test: `[TBD]`
