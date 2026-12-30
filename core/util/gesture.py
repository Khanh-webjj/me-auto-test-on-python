from core.util.android_gesture import AndroidGesture
from core.util.ios_gesture import IOSGesture


_PLATFORM_GESTURES = {
    "android": AndroidGesture,
    "ios": IOSGesture,
}


def _detect_platform(driver):
    capabilities = getattr(driver, "capabilities", {})
    platform_name = capabilities.get("platformName", "") if capabilities else ""
    return platform_name.lower() if platform_name else "android"


class Gesture:
    def __init__(self, driver, platform=None):
        selected_platform = (platform or _detect_platform(driver)).lower()
        gesture_class = _PLATFORM_GESTURES.get(selected_platform)

        if gesture_class is None:
            raise ValueError(
                f"Unsupported platform: {selected_platform}. "
                "Supported platforms are 'android' and 'ios'."
            )

        self._gesture = gesture_class(driver)

    def __getattr__(self, name):
        return getattr(self._gesture, name)
