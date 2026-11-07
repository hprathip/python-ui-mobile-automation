from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import pytest

from config.mobile import APIDEMOS_APK, APPIUM_SERVER, DEVICE_NAME, APIDEMOS_ACTIVITY, APIDEMOS_PACKAGE

pytestmark = pytest.mark.mobile

def test_views_screen_opens():
    options = UiAutomator2Options()
    options.device_name = DEVICE_NAME
    options.app = str(APIDEMOS_APK)

    driver = webdriver.Remote(APPIUM_SERVER, options=options)
    try:
        driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Views").click()
        buttons = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(((AppiumBy.ACCESSIBILITY_ID, "Buttons"))))
        assert buttons.is_displayed(), "Views screen didn't open: 'Buttons' not shown"
    finally:
        driver.quit()

def test_views_screen_opens_without_reinstall():
    options = UiAutomator2Options()
    options.device_name = DEVICE_NAME
    options.app_package = APIDEMOS_PACKAGE
    options.app_activity = APIDEMOS_ACTIVITY

    driver = webdriver.Remote(APPIUM_SERVER, options= options)

    try:
        driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Views").click()
        buttons = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Buttons")))
        assert buttons.is_displayed()
    finally:
        driver.quit()