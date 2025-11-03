import time
import subprocess
import requests
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from config import (
    APPIUM_SERVER_URL,
    CAPABILITES,
    IMPLICIT_WAIT
)

###HANDLE CONNECTION TO APPIUM
###SETUP MOBILE DRIVER
class AppiumDriver:
     
    def __init__(self):
        self.driver = None  # appium driver instance

    def connect(self):
        print(f"Server running at: {APPIUM_SERVER_URL}")
        options = UiAutomator2Options() # options obj to launch app
        options.load_capabilities(CAPABILITES)  # load device settings
        # connect to appium
        self.driver = webdriver.Remote(
            command_executor=APPIUM_SERVER_URL, options=options)
        self.driver.implicitly_wait(IMPLICIT_WAIT)  # wait to get elemetn
        return self.driver

    def quit(self):
        # quit appium
        if self.driver:
            self.driver.quit()
