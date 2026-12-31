from datetime import datetime
from pathlib import Path

import allure
import pytest
from selenium.common.exceptions import WebDriverException

from core.driver.appium_driver import create_driver

@pytest.fixture
def driver():
    driver = create_driver()

    yield driver
    
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield

    if call.when != "call" or call.excinfo is None:
        return

    active_driver = item.funcargs.get("driver")
    if active_driver is None:
        for traceback_entry in call.excinfo.traceback:
            local_driver = traceback_entry.frame.f_locals.get("driver")
            if hasattr(local_driver, "save_screenshot"):
                active_driver = local_driver
                break
    if active_driver is None:
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = (
        Path("reports/screenshots")
        / f"{item.name}_{timestamp}.png"
    )
    screenshot_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        saved = active_driver.save_screenshot(str(screenshot_path))
        if not saved:
            print(
                f"Could not save failure screenshot to {screenshot_path}"
            )
            return
        allure.attach.file(
            str(screenshot_path),
            name="screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
    except (OSError, WebDriverException) as error:
        print(
            f"Could not attach failure screenshot {screenshot_path}: "
            f"{error}"
        )