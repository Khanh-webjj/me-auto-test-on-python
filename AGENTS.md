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
- Tra cứu locator tại docs/LOCATORS_CATALOG.md (chỉ đọc đúng section màn hình cần sửa để tiết kiệm token).

## Commands

- Cài đặt dependencies: `pip install -r requirements.txt`
- Chạy test (cho AI agent / CI — tắt tự động mở browser): `ALLURE_AUTO_OPEN=0 pytest`
- Chạy test local giữ lịch sử Allure (tự generate/open): `pytest`
- Chạy test xóa lịch sử Allure cũ: `pytest --clean-alluredir`
- Xem báo cáo Allure: `allure serve -p 5055 reports/allure-results` hoặc `allure open reports/allure-report`
- Xóa sạch kết quả Allure: `rm -rf reports/allure-results/`

## Current Status

- **Core Android:** Auto-check app bằng `adb -s <udid> shell pm path <app_package>`; app đã cài sẽ bỏ capability `app`, chưa cài lấy APK qua `ResourceManager` (`BSVba_3.3.15_382_202608241527.apk`); `udid` lấy từ config hoặc device đầu tiên trạng thái `device`; set `language=en`, `locale=US`.
- **Config & Driver:** `timeouts.implicit=10`, `explicit=10`, `poll_frequency=0.5`. `Config` đã có các property tương ứng và validate type (timeout `int|float` không bool, flags `bool`, server/platform `str` không rỗng). `create_driver()` (`core/driver/appium_driver.py`) đã gọi `driver.implicitly_wait(config.implicit_wait)` và `DriverFactory.__init_driver()` dùng lại `create_driver()`. `Wait` dùng `Config().explicit_wait` và `Config().poll_frequency`. `core/driver/capabilities.py` đã bỏ định nghĩa `get_ios_options()` trùng tên.
- **Gesture & BasePage:** `Gesture` route theo `platformName` sang `AndroidGesture`/`IOSGesture` (cùng kế thừa `W3CGesture` dùng W3C Actions). `BasePage.long_press()` đã dùng `Gesture(self.driver).long_press_component(...)` (nhận `duration` theo giây, đổi sang ms).
- **Onboarding & Home:** `OnboardingPage` kiểm tra `root()`, `tv_feature_title`, `tv_feature_desc`, chờ title thay đổi khi tap Continue; `test_onboarding.py` dùng fixture `driver` từ `conftest.py`, lặp `range(1, 4)` và tap Continue lần 4 (`wait_for_transition=False`) để kiểm tra `HomePage.is_displayed()`. `HomePage.is_displayed()` không còn tự lưu `onboarding_home_fail.png` (chỉ in tóm tắt UI khi timeout).
- **Dữ liệu XML UI:** Đã thu thập và gộp/loại trùng XML màn Home tại `reports/home_full_hierarchy.xml` (`219,486` bytes, nằm trong `reports/` đã gitignore) để đối chiếu locator màn Home.
- **Tests hiện có:** `5` unit tests (`test_config.py`, `test_resource.py`, `test_smoke.py`, `test_wait.py` có 2 hàm) và `2` E2E Android (`test_device_connection.py`, `test_onboarding.py` — đều dùng fixture `driver` từ `conftest.py`). Chi tiết xem `docs/TEST_CASES.md`.
- **Allure (Giai đoạn 1):** `pytest.ini` dùng `addopts = -v --alluredir=reports/allure-results` (giữ lịch sử). Failure hook trong `conftest.py` lưu và attach screenshot PNG vào `reports/screenshots/` (không attach `page_source`). `pytest_sessionfinish` tự generate/open report (bỏ qua khi `ALLURE_AUTO_OPEN` là `0/false/no/off`, `--collect-only`, thiếu `*-result.json`, hoặc thiếu `allure`/`java`).

## Known Issues & Next Steps

- **Thiếu file XML UI hierarchy các màn còn lại:** Đã có `reports/home_full_hierarchy.xml` cho màn Home, nhưng chưa có XML dump đầy đủ của các màn khác (chọn ảnh/picker, `Photo Editor`, `Brush` panels, popup/paywall `BillingActivity`). Cần thu thập XML thực tế trước khi sửa/thêm locator và viết test E2E mới.
- **Photo Editor & Brush panels chưa hoàn chỉnh:**
  - `components/panels/brush_panel/brush_panel.py` đang rỗng nhưng được import bởi `pages/photo_editor_page.py` (`BrushMainPanel`).
  - `components/panels/brush_image_panel/brush_image_panel.py` import nhầm `brush_panel_locators` thay vì `brush_image_panel_locators` và chưa implement `check_active` của `Panel`.
  - `components/panels/brush_image_panel/brush_image_panel_locators.py` typo `AJUST_BUTTON_ID` (khai báo là `ADJUST_BUTTON_ID`).
  - `pages/photo_editor_page/photo_editor_page.py`: `PhotoEditorMainPanel` chưa implement `check_active`; `long_press_compare_button()` gọi `super().find_element(...)` (không tồn tại) và truyền element thay vì locator cho `super().long_press(...)`; `scroll_to_button()` gọi sai tên `horizontal_scroll_view()` (đúng là `main_panel_horizontal_scroll_view()`), thiếu `*` unpack locator và dùng `self.gesture` chưa khởi tạo.
  - `pages/photo_editor_page/photo_edito_page_locators.py`: `insert_button()` trả về `AppiumBy.XPATH` cho giá trị resource ID; thiếu `@staticmethod` cho `CANVAS_ID`, `BACK_BUTTON_ID`, `UNDO_BUTTON_ID`, `REDO_BUTTON_ID`, `COMPARE_BUTTON_ID`, `SAVE_BUTTON_ID`.
  - Tồn tại song song `pages/photo_editor_page.py` và package `pages/photo_editor_page/`.
- **`android.udid` rỗng:** Hiện tự chọn device đầu tiên trạng thái `device` từ `adb devices`, có rủi ro chọn nhầm khi chạy trên máy có nhiều emulator/device. Cần set `android.udid` cụ thể hoặc thêm rule/CLI option chọn thiết bị.
- **`android.app_activity` rỗng:** Trong `config/config.yaml` đang để rỗng; nếu cần cố định khi chạy test, có thể điền activity thực tế (`com.duygiangdg.magiceraser.activities.MainActivity` đã quan sát được khi tạo session Appium).
- **Xác nhận popup sau Onboarding:** Quan sát thực tế sau màn Onboarding thứ 4, app chuyển qua `HomeActivity` rồi mở `BillingActivity` (paywall) đè lên; cần xử lý rõ trong test/page nếu `test_onboarding.py` gặp popup này.
- **Cấu hình iOS:** `ios.bundle_id`, `ios.udid` và signing keys đang rỗng; cần điền khi chạy trên thiết bị iOS thật.
- **Allure (Giai đoạn 2):** Cân nhắc gắn thêm `@allure.feature` / `@allure.step` vào tests/pages/components nếu cần báo cáo chi tiết theo từng bước.
- **Dọn code (tùy chọn):** Đổi tên `pages/photo_editor_page/photo_edito_page_locators.py` thành `photo_editor_page_locators.py` kèm cập nhật import khi có đợt refactor.
- Danh sách test case: xem `docs/TEST_CASES.md`.
