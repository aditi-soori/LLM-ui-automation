import time
from typing import List, Dict
from appium.webdriver.common.appiumby import AppiumBy

###EXECUTE UI ACTIONS
class ActionExecutor:

    def __init__(self, helpers):
        self.helpers = helpers

    def execute_actions(self, action_list: List[Dict], command: str = "") -> List[Dict]:
        results = []
        ##loop through action_list
        for i, action in enumerate(action_list, 1):
            try:
                result = self.execute_single_action(action, i)
                results.append(result)
                ##success
                if result.get("status") == "success":
                    print(f"{command} - success")
                else:
                    print(f"{command} - failure")##when action fails

            except Exception:
                results.append({"status": "failed"})
                print(f"{command} - failure")
                continue

        return results

    def execute_single_action(self, action: Dict, step_num: int) -> Dict:
        action_type = action.get("action", "unknown")
        ##action to method map
        handlers = {
            "click": self.execute_click,
            "scroll": self.execute_scroll,
            "find_and_click_ending": self.execute_find_and_click_ending,
            "back": self.execute_back,
            "get_text": self.execute_get_text,
            "input": self.execute_input,
            "wait": self.execute_wait,
        }

        handler = handlers.get(action_type)
        if handler:
            return handler(action, step_num)
        else:
            return {"status": "skipped"} ##when action undef/unknown

    def execute_click(self, action: Dict, step_num: int) -> Dict:
        ###handle click
        #default -> get by text
        by = action.get("by", "text")
        target = action["target"]
        element = self.helpers.find_element(by, target)
        element.click()
        return {"status": "success"}

    def execute_scroll(self, action: Dict, step_num: int) -> Dict:
        ###scroll up/down
        direction = action.get("direction", "down")
        self.helpers.scroll(direction)
        return {"status": "success"}

    def execute_find_and_click_ending(self, action: Dict, step_num: int) -> Dict:
        ###to find elements ending with 
        suffix = action.get("text_suffix", "")
        element = self.helpers.find_element_ending_with(suffix)
        element.click()
        return {"status": "success"}

    def execute_back(self, action: Dict, step_num: int) -> Dict:
        ###go back 
        self.helpers.go_back()
        return {"status": "success"}

    def execute_get_text(self, action: Dict, step_num: int) -> Dict:
        ###get text to return element's text/value
        by = action.get("by", "text")
        target = action["target"]

        element = self.helpers.find_element(by, target)
        text = element.text

        return {"status": "success", "text": text}

    def execute_input(self, action: Dict, step_num: int) -> Dict:
        # handle input action -> find element by locator if specified otherwise find element by whatever is currently selected/focused
        by = action.get("by", "text")
        target = action.get("target", "")
        text = action.get("text", "")
        ##if input box label is specified
        if by and target:
            try:
                element = self.helpers.find_element(by, target)
                element.clear() #clear existing text
                element.send_keys(text) #new text
                return {"status": "success"}
            except:
                pass #fail
        ##find element if it was clicked/ focused  i.e only if prev action was click       
        try:
            element = self.helpers.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().focused(true)')
            element.clear()
            element.send_keys(text)
            return {"status": "success"}
        except:
            pass #fail

        return {"status": "failed"}

    def execute_wait(self, action: Dict, step_num: int) -> Dict:
        ##wait action
        seconds = action.get("seconds", 2)
        time.sleep(seconds)
        return {"status": "success"}
