from pathlib import Path
import yaml


PROJECT_ROOT = Path(__file__).parent.parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "config.yaml"

class Config:
    def __init__(self):
        self.config = self.load_config()

    @staticmethod
    def load_config():
        if not CONFIG_PATH.exists():
            raise FileNotFoundError(
                f"Config file not found at {CONFIG_PATH}"
            )

        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)

        if not isinstance(config, dict) or not config:
            raise ValueError("Config file is empty or invalid")

        return config

    def get(self, *keys):
        value = self.config

        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                raise KeyError(f"Key '{key}' not found in config")
        
        return value

    @staticmethod
    def _validate_timeout(key, value, allow_zero=True):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(
                f"Config key '{key}' must be int or float, got "
                f"{type(value).__name__}: {value!r}"
            )
        if allow_zero and value < 0:
            raise ValueError(
                f"Config key '{key}' must be >= 0, got {value!r}"
            )
        if not allow_zero and value <= 0:
            raise ValueError(
                f"Config key '{key}' must be > 0, got {value!r}"
            )
        return value

    @staticmethod
    def _validate_bool(key, value):
        if type(value) is not bool:
            raise TypeError(
                f"Config key '{key}' must be bool, got "
                f"{type(value).__name__}: {value!r}"
            )
        return value

    @staticmethod
    def _validate_non_empty_string(key, value):
        if not isinstance(value, str):
            raise TypeError(
                f"Config key '{key}' must be str, got "
                f"{type(value).__name__}: {value!r}"
            )
        if not value.strip():
            raise ValueError(
                f"Config key '{key}' must not be empty, got {value!r}"
            )
        return value

    @property 
    def appium_server_url(self):
        value = self.get("appium", "server_url")
        return self._validate_non_empty_string(
            "appium.server_url", value
        )

    @property
    def platform(self):
        value = self.get("platform")
        return self._validate_non_empty_string("platform", value)

    @property
    def appium_app_wait_activity(self):
        return self.get("android", "appium:appWaitActivity")

    @property 
    def platform_name(self):
        value = self.get("android", "platform_name")
        return self._validate_non_empty_string(
            "android.platform_name", value
        )

    @property 
    def automation_name(self):
        return self.get("android", "automation_name")

    @property 
    def device_name(self):
        return self.get("android", "device_name")

    @property 
    def app_package(self):
        return self.get("android", "app_package")

    @property
    def udid(self):
        return self.config.get("android", {}).get("udid")

    @property
    def app_activity(self):
        return self.config.get("android", {}).get("app_activity")

    @property 
    def no_reset(self):
        value = self.get("android", "no_reset")
        return self._validate_bool("android.no_reset", value)

    @property 
    def auto_grant_permissions(self):
        value = self.get("android", "auto_grant_permissions")
        return self._validate_bool(
            "android.auto_grant_permissions", value
        )

    @property 
    def explicit_wait(self):
        value = self.get("timeouts", "explicit")
        return self._validate_timeout("timeouts.explicit", value)

    @property
    def implicit_wait(self):
        value = self.get("timeouts", "implicit")
        return self._validate_timeout("timeouts.implicit", value)

    @property
    def poll_frequency(self):
        value = self.get("timeouts", "poll_frequency")
        return self._validate_timeout(
            "timeouts.poll_frequency", value, allow_zero=False
        )

    @property
    def ios_platform_name(self):
        value = self.get("ios", "platform_name")
        return self._validate_non_empty_string(
            "ios.platform_name", value
        )

    @property
    def ios_automation_name(self):
        return self.get("ios", "automation_name")

    @property
    def ios_device_name(self):
        return self.get("ios", "device_name")

    @property
    def ios_bundle_id(self):
        return self.get("ios", "bundle_id")

    @property
    def ios_udid(self):
        return self.get("ios", "udid")

    @property
    def ios_no_reset(self):
        value = self.get("ios", "no_reset")
        return self._validate_bool("ios.no_reset", value)

    @property
    def ios_auto_accept_alerts(self):
        value = self.get("ios", "auto_accept_alerts")
        return self._validate_bool(
            "ios.auto_accept_alerts", value
        )

    @property
    def ios_xcode_org_id(self):
        return self.get("ios", "xcode_org_id")

    @property
    def ios_xcode_signing_id(self):
        return self.get("ios", "xcode_signing_id")

    @property
    def ios_updated_wda_bundle_id(self):
        return self.get("ios", "updated_wda_bundle_id")