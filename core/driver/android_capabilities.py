import subprocess

from appium.options.android import UiAutomator2Options

from core.util.config import Config
from core.util.resource import ResourceManager


APK_FILENAME = "BSVba_3.3.15_382_202608241527.apk"


def _get_target_udid(config):
    if config.udid:
        return config.udid

    result = subprocess.run(
        ["adb", "devices"],
        capture_output=True,
        text=True,
        check=True,
    )
    for line in result.stdout.splitlines()[1:]:
        fields = line.split("\t")
        if len(fields) >= 2 and fields[1] == "device":
            return fields[0]

    raise RuntimeError(
        "No connected Android device with status 'device' was found"
    )


def _is_app_installed(udid, app_package):
    result = subprocess.run(
        ["adb", "-s", udid, "shell", "pm", "path", app_package],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0 and "package:" in result.stdout


def get_android_options():
    config = Config()
    options = UiAutomator2Options()
    udid = _get_target_udid(config)

    options.platform_name = config.platform_name
    options.automation_name = config.automation_name
    options.device_name = config.device_name
    options.udid = udid
    options.language = "en"
    options.locale = "US"
    options.app_package = config.app_package
    if config.app_activity:
        options.app_activity = config.app_activity
    options.set_capability(
        "appium:appWaitActivity", config.appium_app_wait_activity
    )
    options.no_reset = config.no_reset
    options.auto_grant_permissions = config.auto_grant_permissions

    if not _is_app_installed(udid, config.app_package):
        options.app = ResourceManager.get_app(APK_FILENAME)

    return options
