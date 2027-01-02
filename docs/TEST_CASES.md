# Test Cases

## Tổng quan

- Tổng số test: `5 Unit | 2 E2E` (`7 Done | 2 Draft | 0 Skipped`).
- Theo trạng thái: `Done / Draft / Skipped`.
- Phạm vi platform: `Chỉ có test Android (chưa có test iOS)`.
- Quy ước ID: `TC-<MODULE>-<SỐ>`.
- `Done`: test case đã có test function thực tế và đang được duy trì.
- `Draft`: test case dự kiến nhưng chưa có test function thực tế.
- `Skipped`: test case có test function nhưng bị bỏ qua theo thiết kế hoặc điều kiện chạy.
- Pass/Fail xem ở Allure Report; bảng này chỉ mô tả test case và trạng thái duy trì.

## 1. Core / Config / Utilities (Unit)

| ID | File :: Test function | Kịch bản kiểm tra | Trạng thái |
|---|---|---|---|
| TC-CONFIG-001 | `tests/test_config.py :: test_config` | Đọc config hiện tại và xác nhận server URL, appWaitActivity, platform name, automation name, app package đúng giá trị mong đợi. | Done |
| TC-RESOURCE-001 | `tests/test_resource.py :: test_get_app_resource_path` | Lấy đường dẫn APK từ ResourceManager và xác nhận path tồn tại, là file. | Done |
| TC-SMOKE-001 | `tests/test_smoke.py :: test_python_environment` | Smoke check môi trường Python bằng assertion cơ bản. | Done |
| TC-WAIT-001 | `tests/test_wait.py :: test_wait_uses_configured_explicit_timeout` | Khởi tạo Wait với Mock và xác nhận timeout bằng explicit timeout cấu hình (`10`). | Done |
| TC-WAIT-002 | `tests/test_wait.py :: test_clickable_wait_returns_clickable_element` | Dùng Wait với timeout ngắn và locator mock để xác nhận element clickable được trả về đúng instance. | Done |

## 2. Connection & Onboarding (E2E - Android)

| ID | File :: Test function | Kịch bản kiểm tra | Trạng thái | Ghi chú |
|---|---|---|---|---|
| TC-CONNECTION-001 | `tests/test_device_connection.py :: test_device_connection` | Dùng fixture `driver` từ `conftest.py`, kiểm tra session/capabilities và `current_package`. | Done | Fixture `driver` tự tạo và đóng session. |
| TC-ONBOARDING-001 | `tests/test_onboarding.py :: test_complete_onboarding_flow` | Dùng fixture `driver` từ `conftest.py`, kiểm tra onboarding root (screen 1), lặp tap Continue qua screen 1–3 và kiểm tra title/description của screen 2–4, tap Continue lần 4 (`wait_for_transition=False`) rồi kiểm tra `HomePage.is_displayed()`. | Done | Fixture `driver` tự tạo và đóng session. |

## 3. Home / Photo Editor (E2E - Android, dự kiến mở rộng)

| ID | File :: Test function | Kịch bản kiểm tra | Trạng thái | Ghi chú |
|---|---|---|---|---|
| TC-HOME-001 | — | Mở Home screen và xác nhận root/các action chính. | Draft | Chưa có test function trong `tests/`; đã có `reports/xml_snapshots/home.xml`, `reports/home_full_hierarchy.xml` và `docs/LOCATORS_CATALOG.md` để viết test. |
| TC-PHOTO-EDITOR-001 | — | Mở Photo Editor và xác nhận panel/tool chính. | Draft | Chưa có test function trong `tests/`; đã có XML `photo_editor_main` + các sub-panel (`editor_brush`, `editor_adjust`, `editor_crop`...) và `docs/LOCATORS_CATALOG.md`. Còn thiếu `editor_brush_image_panel` và còn lỗi/file rỗng trong POM. |

## Ghi chú bảo trì

- Chỉ cập nhật bảng này khi thêm, sửa hoặc xóa test case.
- Không nhét step dài vào bảng; giữ kịch bản ngắn, rõ và dùng Allure Report để xem Pass/Fail chi tiết.
