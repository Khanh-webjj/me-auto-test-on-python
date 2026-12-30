from core.driver.android_capabilities import get_android_options
from core.driver.ios_capabilities import get_ios_options
from core.util.config import Config


_PLATFORM_OPTIONS = {
    "android": get_android_options,
    "ios": get_ios_options,
}


def get_options(platform=None):
    selected_platform = (platform or Config().platform).lower()
    builder = _PLATFORM_OPTIONS.get(selected_platform)

    if builder is None:
        raise ValueError(
            f"Unsupported platform: {selected_platform}. "
            "Supported platforms are 'android' and 'ios'."
        )

    return builder()


def get_ios_options():
    return _PLATFORM_OPTIONS["ios"]()