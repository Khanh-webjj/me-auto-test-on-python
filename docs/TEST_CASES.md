# Test Cases

## Tổng quan

- Tổng số test: `5 Unit | 2 E2E`.
- Theo trạng thái: `Done / Draft / Skipped` — hiện có `Done` và `Draft`; chưa có `Skipped`.
- Phạm vi platform: `Chỉ hỗ trợ Android (chưa hỗ trợ iOS)`.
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

## 2. Onboarding (E2E - Android)

| ID | File :: Test function | Kịch bản kiểm tra | Trạng thái | Ghi chú |
|---|---|---|---|---|
| TC-CONNECTION-001 | `tests/test_device_connection.py :: test_device_connection` | Tạo Appium session, xác nhận session/device/capabilities và current package; đóng driver trong finally. | Done | E2E Android kết nối Appium/device, không thuộc onboarding. |
| TC-ONBOARDING-001 | `tests/test_onboarding.py :: test_complete_onboarding_flow` | Mở app, xác nhận onboarding screen 1, tap Continue qua 4 screen, xác nhận text từng screen, tap Continue lần 4 sang Home và xác nhận Home root. | Done | Chạy trên emulator-5554 đã pass sau verify timeout/config. |

## 3. Home / Photo Editor (E2E - Android, dự kiến mở rộng)

| ID | File :: Test function | Kịch bản kiểm tra | Trạng thái | Ghi chú |
|---|---|---|---|---|
| TC-HOME-001 | — | Mở Home screen và xác nhận root/các action chính. | Draft | Chưa có test function thực tế trong `tests/`. |
| TC-PHOTO-EDITOR-001 | — | Mở Photo Editor và xác nhận panel/tool chính. | Draft | Chưa có test function thực tế trong `tests/`. |

## Ghi chú bảo trì

- Chỉ cập nhật bảng này khi thêm, sửa hoặc xóa test case.
- Không nhét step dài vào bảng; giữ kịch bản ngắn, rõ và dùng Allure Report để xem Pass/Fail chi tiết.
