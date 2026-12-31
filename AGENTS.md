# AGENTS.md

## Project Rules

- Dùng pytest + Appium; tuân thủ mô hình Page Object Model (POM).
- Gesture Android/iOS dùng W3C Actions (`PointerInput`/`ActionChains`); tuyệt đối không dùng `TouchAction`/`MultiAction`.
- Android/iOS capabilities và platform-specific logic tách ở `core/`; giữ nguyên `components/` và `resources/` ở root.
- Giữ `PhotoEditorMainPanel` trong `pages/photo_editor_page/photo_editor_page.py`.
- Không tự ý đổi `timeouts.implicit` về `0` (đã chốt `10` theo yêu cầu dự án để chờ các màn load chậm; lưu ý không cộng dồn khi viết các hàm check negative/invisibility).
- Không tự ý đổi tên file typo `pages/photo_editor_page/photo_edito_page_locators.py` trừ khi có yêu cầu rõ ràng (nếu đổi phải cập nhật toàn bộ import).
- Không mở Allure static report bằng `file://`; dùng `allure serve` hoặc `allure open`.
- Khi thêm, xóa hoặc di chuyển file/folder làm thay đổi cấu trúc dự án, phải tự động cập nhật mục ## Cấu trúc dự án trong README.md cho khớp.
- Mỗi lần commit/push lên Git phải kèm mô tả ngắn gọn các thay đổi thực tế (Conventional Commits: title + gạch đầu dòng trong body).

## Commands

- Cài đặt dependencies: `pip install -r requirements.txt`
- Chạy test (cho AI agent / CI — tắt tự động mở browser): `ALLURE_AUTO_OPEN=0 pytest`
- Chạy test local giữ lịch sử Allure (tự generate/open): `pytest`
- Chạy test xóa lịch sử Allure cũ: `pytest --clean-alluredir`
- Xem báo cáo Allure: `allure serve -p 5055 reports/allure-results` hoặc `allure open reports/allure-report`
- Xóa sạch kết quả Allure: `rm -rf reports/allure-results/`

## Current Status

- **Core Android:** Auto-check app bằng `adb -s <udid> shell pm path <app_package>`; app đã cài sẽ bỏ capability `app`, chưa cài lấy APK qua `ResourceManager`; `udid` lấy từ config hoặc device đầu tiên trạng thái `device`; set `language=en`, `locale=US`.
- **Config & Driver:** `timeouts.implicit=10`, `explicit=10`, `poll_frequency=0.5`. `Config` đã có các property tương ứng và validate type (timeout `int|float` không bool, flags `bool`, server/platform `str` không rỗng). `DriverFactory` dùng `config.implicit_wait`; `Wait` dùng `Config().explicit_wait` và `Config().poll_frequency`.
- **Onboarding:** Đã sửa locator `feature_title`, typo `feature_discribe`, thiếu `()`; thêm wait title thay đổi và tap Continue lần 4 để sang Home. `test_onboarding.py` pass trên `emulator-5554`.
- **Allure (Giai đoạn 1):** `pytest.ini` xuất kết quả vào `reports/allure-results/` (giữ lịch sử). Failure hook attach screenshot PNG (không attach `page_source`). `conftest.py` (`sessionfinish`) tự generate/open report (tắt bằng `ALLURE_AUTO_OPEN=0`). CLI/Java đã sẵn sàng.

## Known Issues & Next Steps

- **`android.udid` rỗng:** Hiện tự chọn device đầu tiên trạng thái `device` từ `adb devices`, có rủi ro chọn nhầm khi chạy trên máy có nhiều emulator/device. Cần set `android.udid` cụ thể hoặc thêm rule/CLI option chọn thiết bị.
- **`android.app_activity` rỗng:** Nếu Appium không tự resolve được activity, cần điền activity thực tế hoặc `appium:appActivity`.
- **Xác nhận APK Android:** Kiểm tra đúng package/activity của `BSVba_3.3.15_382_202608241527.apk` trước khi chạy production.
- **Cấu hình iOS:** `ios.bundle_id`, `ios.udid` và signing keys đang rỗng; cần điền khi chạy trên thiết bị iOS thật.
- **Allure (Giai đoạn 2):** Cân nhắc gắn thêm `@allure.feature` / `@allure.step` vào tests/pages/components nếu cần báo cáo chi tiết theo từng bước.
- **Dọn code (tùy chọn):** Đổi tên `pages/photo_editor_page/photo_edito_page_locators.py` thành `photo_editor_page_locators.py` kèm cập nhật import khi có đợt refactor.
- Danh sách test case: xem `docs/TEST_CASES.md`.
