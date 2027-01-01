from appium import webdriver

from core.driver.capabilities import get_options
from core.util.config import Config


def create_driver(platform=None):
    config = Config()
    selected_platform = platform or config.platform
    options = get_options(selected_platform)

    driver = webdriver.Remote(
        command_executor=config.appium_server_url,
        options=options
    )
    driver.implicitly_wait(config.implicit_wait)
    return driver

