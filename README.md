# meAutoTestOnPy

## Tổng quan

- Dự án kiểm thử tự động bằng pytest và Appium.
- Áp dụng mô hình Page Object Model (POM) cho page/component.
- Gesture dùng W3C Actions với `PointerInput`/`ActionChains`; không dùng `TouchAction`/`MultiAction`.

## Cấu trúc dự án

```text
.
├── config.yaml
├── conftest.py
├── pytest.ini
├── requirements.txt
├── components/
│   ├── base_component.py
│   └── panels/
│       ├── brush_panel/
│       └── brush_image_panel/
├── core/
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
│   ├── base_page.py
│   ├── home_page/
│   ├── onboarding_page/
│   └── photo_editor_page/
├── resources/
│   └── apps/
└── tests/
```

## Trạng thái & Vấn đề

| File | Vai trò | Vấn đề / TODO |
|---|---|---|
| `core/util/config.py` | Đọc và truy cập cấu hình từ `config.yaml` | Không có property cho `timeouts.implicit`; key hiện chỉ truy cập được qua `get("timeouts", "implicit")`. |
| `config.yaml` | Cấu hình Appium, Android và timeout | Có `timeouts.implicit`, nhưng `Config` chưa map key này thành property. |
| `core/driver/driver_factory.py` | Tạo và quản lý driver theo thread | Dùng `config.platform`, nhưng `Config` không có property `platform`; dùng `getattr(config, "implicit_wait", 10)`, nhưng `Config` không có property `implicit_wait`. |
| `core/util/config.py` | Đọc và truy cập cấu hình | `Config.get()` không validate kiểu dữ liệu; các type trong YAML chưa được kiểm tra tường minh. |

## Cài đặt & Chạy test

- Cài đặt: `[TBD]`
- Chạy test: `[TBD]`
