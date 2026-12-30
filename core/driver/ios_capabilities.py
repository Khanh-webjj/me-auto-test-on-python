from appium.options.ios import XCUITestOptions

from core.util.config import Config


def get_ios_options():
    config = Config()
    options = XCUITestOptions()

    options.platform_name = config.ios_platform_name
    options.automation_name = config.ios_automation_name
    options.device_name = config.ios_device_name

    bundle_id = config.ios_bundle_id
    if bundle_id:
        options.bundle_id = bundle_id

    udid = config.ios_udid
    if udid:
        options.udid = udid

    options.no_reset = config.ios_no_reset
    options.auto_accept_alerts = config.ios_auto_accept_alerts

    xcode_org_id = config.ios_xcode_org_id
    if xcode_org_id:
        options.xcode_org_id = xcode_org_id

    xcode_signing_id = config.ios_xcode_signing_id
    if xcode_signing_id:
        options.xcode_signing_id = xcode_signing_id

    updated_wda_bundle_id = config.ios_updated_wda_bundle_id
    if updated_wda_bundle_id:
        options.updated_wda_bundle_id = updated_wda_bundle_id

    return options
