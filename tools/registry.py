
import json

from tools.utility import (
    get_current_time,
    get_current_date,
    calculate
)

from tools.browser import (
    open_website,
    search_google
)

from tools.system_tools import open_application


# Functions Manu AI is allowed to execute
TOOL_FUNCTIONS = {
    "get_current_time": get_current_time,
    "get_current_date": get_current_date,
    "calculate": calculate,
    "open_website": open_website,
    "search_google": search_google,
    "open_application": open_application
}


# Tool descriptions provided to Groq
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current local time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_date",
            "description": "Get today's date.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression, such as 250 * 20."
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "open_website",
            "description": "Open an approved website in the browser.",
            "parameters": {
                "type": "object",
                "properties": {
                    "site": {
                        "type": "string",
                        "enum": [
                            "google",
                            "youtube",
                            "github",
                            "linkedin",
                            "gmail"
                        ]
                    }
                },
                "required": ["site"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_google",
            "description": "Search Google for information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "What the user wants to search for."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "open_application",
            "description": "Open an approved Windows application.",
            "parameters": {
                "type": "object",
                "properties": {
                    "application": {
                        "type": "string",
                        "enum": [
                            "notepad",
                            "calculator",
                            "explorer",
                            "file explorer",
                            "cmd",
                            "command prompt",
                            "paint",
                            "chrome",
                            "google chrome",
                            "vscode",
                            "vs code",
                            "visual studio code"
                        ]
                    }
                },
                "required": ["application"]
            }
        }
    }
]


def execute_tool(tool_name, arguments):

    function = TOOL_FUNCTIONS.get(tool_name)

    if function is None:
        return "Error: This tool is not approved."

    try:
        if isinstance(arguments, str):
            arguments = json.loads(arguments)

        if not isinstance(arguments, dict):
            return "Error: Invalid tool arguments."

        return str(function(**arguments))

    except Exception as error:
        return f"Tool execution failed: {error}"
