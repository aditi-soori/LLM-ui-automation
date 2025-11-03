import os

OLLAMA_API_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5-coder:3b"
OLLAMA_TIMEOUT = 60


APPIUM_SERVER_URL = "http://127.0.0.1:4723"

CAPABILITES = {
    "platformName": "Android",
    "automationName": "UiAutomator2",
    "deviceName": "emulator-5554",
    "appPackage": "com.example.demo_app",
    "appActivity": ".MainActivity",
}

SCROLL_WAIT_TIME = 1
ACTION_WAIT_TIME = 1.5
IMPLICIT_WAIT = 10
