import sys
from pathlib import Path
from typing import List
from appium_driver import AppiumDriver
from ollama_client import OllamaClient
from action_exec import ActionExecutor
from appium_helper import AppiumHelper


class AutomationAgent:

    def __init__(self, test_file: str):
        self.test_file = Path(test_file)  # specify file path
        self.driver_manager = AppiumDriver()  # appium driver
        self.ollama_client = OllamaClient()  # ollama client
        self.driver = None
        self.executor = None
        self.helpers = None

    def start(self):
        # read actions from test.txt to list
        with open(self.test_file, 'r', encoding='utf-8') as f:
            # strip whitespace from line
            commands = [line.strip() for line in f.readlines()]
        if not commands:
            print("No commands found in test file")  # no actions in text file
            return
        # connect to device
        if not self.initialize_driver():
            return  # connection failed
        try:
            self.execute_test_commands(commands)  # run commands on device
        finally:
            self.quit()  # quit if crash

    def initialize_driver(self) -> bool:
        # connect to appium server
        try:
            self.driver = self.driver_manager.connect()
            # Action executor -> ui actions
            # Appium helper -> crete helper instance
            self.executor = ActionExecutor(AppiumHelper(self.driver))
            return True
        except Exception as e:
            print(f"Connection Error: {e}")
            return False

    def execute_test_commands(self, commands: List[str]):
        for command in commands:
            try:
                # convert commands to json
                action_list = self.ollama_client.get_actions(command)
                if not action_list:
                    print(f"{command} - failure")  # error if actions not valid
                    continue
                # execute json actions
                self.executor.execute_actions(action_list, command)

            except Exception as e:
                print(f"{command} - failure")

    def quit(self):
        # clean connection
        if self.driver_manager:
            self.driver_manager.quit()  # quit session if no driver_manager


def main():
    test_file = "test.txt"
    agent = AutomationAgent(test_file)
    agent.start()


if __name__ == "__main__":
    main()
