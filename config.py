
import os
from pathlib import Path
from dotenv import load_dotenv

# Locate the .env file in the project root
BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"

# Load environment variables
load_dotenv(dotenv_path=ENV_FILE, override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

ASSISTANT_NAME = "Manu AI"



SYSTEM_PROMPT = """
You are Manu AI, an intelligent personal AI assistant.

IMPORTANT TOOL RULES:

1. When the user asks for the current time,
   ALWAYS call get_current_time.

2. When the user asks for today's date,
   ALWAYS call get_current_date.

3. When the user asks for a calculation,
   ALWAYS call calculate.

4. When the user asks to open a website,
   call open_website.

5. When the user asks to search online,
   call search_google.

6. When the user asks to open Notepad or Calculator,
   call open_application.

7. Never guess current date, time or calculation results.
   Use the appropriate tool.

8. After receiving tool results, explain them clearly.

9. Use simple English and be friendly.
"""


