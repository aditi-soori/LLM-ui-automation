import json
import requests
from typing import List, Dict, Optional
from config import OLLAMA_API_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT

# CONVERT NATURAL LANGAUGE USER INSTRUCTION TO JSON LIST OF ACTIONS


class OllamaClient:
    def __init__(self, api_url: str = OLLAMA_API_URL, model: str = OLLAMA_MODEL):
        self.api_url = api_url
        self.model = model
        self.timeout = OLLAMA_TIMEOUT

    def create_prompt(self, user_command: str) -> str:
        return f"""You are a ui automation agent. Convert commands to JSON actions.

    RULES:
    1. Return ONLY JSON array: [ ... ]
    2. Commands are case-insensitive
    3. For actions that require clicking on and input field , user specifies click on input field <target>
    4. User can give synonymous user action command for example check/find/search/get text for are all the same and so are select/click, enter/input.

    ACTIONS:
    click on input field: {{"action": "click", "by": "class", "target": "android.widget.EditText"}}
    click : {{"action": "click", "by": "text", "target": "element_name"}}
    scroll: {{"action": "scroll", "direction": "down"}}
    get text: {{"action": "get_text", "by": "text_contains", "target": "text"}}
    wait: {{"action": "wait", "seconds": 2}}
    back: {{"action": "back"}}
    click ending with: {{"action": "find_and_click_ending", "text_suffix": "1234"}}
    enter: {{"action": "input", "by": "class", "target": "android.widget.EditText", "text": "text"}}

    Command: "{user_command}"

    JSON:"""

    def extract_json(self, raw_response: str) -> str:
        # raw text -> json
        start = raw_response.find("[")  # list opening
        end = raw_response.rfind("]")  # close
        return raw_response[start:end + 1]

    def get_actions(self, user_command: str) -> List[Dict]:
        headers = {"Content-Type": "application/json"}
        payload = {
            "model": self.model,
            "prompt": self.create_prompt(user_command),
            "stream": False
        }

        # POST request to send commands to Ollama and get action list response
        response = requests.post(
            self.api_url, headers=headers, json=payload, timeout=self.timeout)
        data = response.json()  # rJSON -> dict
        raw_response = data.get("response", "")  # response field from json
        # extract and parse actions into list of dicts
        # extract action and target
        actions = json.loads(self.extract_json(raw_response))
        return actions
