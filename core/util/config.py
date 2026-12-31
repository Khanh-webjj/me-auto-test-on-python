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

    @property 
    def appium_server_url(self):
        return self.get("appium", "server_url")

    @property
    def platform(self):
        return self.get("platform")

    @property
    def appium_app_wait_activity(self):
        return self.get("android", "appium:appWaitActivity")

    @property 
    def platform_name(self):
        return self.get("android", "platform_name")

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
        return self.get("android", "no_reset")

    @property 
    def auto_grant_permissions(self):
        return self.get("android", "auto_grant_permissions")

    @property 
    def explicit_wait(self):
        return self.get("timeouts", "explicit")

    @property
    def ios_platform_name(self):
        return self.get("ios", "platform_name")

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
        return self.get("ios", "no_reset")

    @property
    def ios_auto_accept_alerts(self):
        return self.get("ios", "auto_accept_alerts")

    @property
    def ios_xcode_org_id(self):
        return self.get("ios", "xcode_org_id")

    @property
    def ios_xcode_signing_id(self):
        return self.get("ios", "xcode_signing_id")

    @property
    def ios_updated_wda_bundle_id(self):
        return self.get("ios", "updated_wda_bundle_id")