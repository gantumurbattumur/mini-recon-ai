import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# -----------------------------------------------------
# Load environment variables from .env
# -----------------------------------------------------
load_dotenv()  

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not found. Add it to your .env file.")

genai.configure(api_key=API_KEY)


def generate_ai_for_issues(issues):
    """
    Takes a list of trade issues and returns a list of cause/action objects.
    Uses batch prompting for speed.
    """

    if not issues:
        return []

    prompt = """
You are a financial reconciliation expert.

For the provided list of issues, return a JSON array where each element has:
{
  "cause": "1 sentence describing the root cause (short)",
  "action": "1 sentence describing the recommended action (short)"
}

Keep responses extremely short and clean.
"""

    issues_json = json.dumps(issues, indent=2)

    full_prompt = prompt + "\n\nIssues:\n" + issues_json

    response = genai.GenerativeModel("gemini-2.0-flash").generate_content(
        full_prompt,
        generation_config={
            "response_mime_type": "application/json"
        }
    )

    try:
        return json.loads(response.text)
    except json.JSONDecodeError:
        # fallback: prevent app crash
        return [
            {
                "cause": "Unable to generate explanation.",
                "action": "Review manually."
            }
            for _ in issues
        ]
