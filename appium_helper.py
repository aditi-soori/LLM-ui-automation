import time
from appium.webdriver.common.appiumby import AppiumBy
from config import SCROLL_WAIT_TIME

###DEFINE APPIUM DRIVER ACTIONS
class AppiumHelper:

    def __init__(self, driver):
        self.driver = driver

    def find_element(self, by: str, target: str):
        print(f"Searching: {by}='{target}'")
        #find element by exact text match to ui
        if by == "text":
            return self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,f'new UiSelector().text("{target}")' )
        #find element if it has part of target string
        elif by == "text_contains":
            return self.driver.find_element( AppiumBy.ANDROID_UIAUTOMATOR,f'new UiSelector().textContains("{target}")')
        #find by accessibility id
        elif by == "desc":
            return self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, target)
        #find by locator
        elif by == "xpath":
            return self.driver.find_element(AppiumBy.XPATH, target)
        #find by ui class name
        elif by == "class":
            return self.driver.find_element(AppiumBy.CLASS_NAME, target) ##for edit text
        else:
           print("Error")

 
    def find_element_ending_with(self, suffix: str):
        ## for finding elements that end with specific strings -- for masked strings with last digits visible
        print(f"Searching for element ending with: '{suffix}'")
        return self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().textMatches(".*{suffix}$")' )

    def scroll(self, direction: str = "down"):
        size = self.driver.get_window_size()
        center = size["width"] / 2 #screen center
        start_y = size["height"] * 0.8 ##bottom of screen -- 80p of height
        end_y = size["height"] * 0.2  ##top 

        if direction == "down":
            self.driver.swipe(int(center), int(start_y), int(center), int(end_y), 800) #scroll down
        else:
            self.driver.swipe(int(center), int(end_y), int(center), int(start_y), 800) #scroll up

        time.sleep(SCROLL_WAIT_TIME) #wait after scrolling

    def go_back(self):
        #Button accessibility id
        elements = self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "Back Button")
        if elements:
            elements[0].click()
            return
         # hardcoded backbutton with arrow in my app 
        elements = self.driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("←")')
        if elements:
            elements[0].click()
            return
        #device back button
        self.driver.back()
