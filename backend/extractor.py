from groq import Groq
import json
import re

# initialize Groq client
client = Groq(api_key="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")


def extract_meeting_info(transcript):

    prompt = f"""
You are an AI meeting assistant.

From the meeting transcript extract:
1. Decisions made
2. Action items
3. Responsible person
4. Deadlines

Return ONLY JSON in this format:

{{
 "decisions": [],
 "action_items": [
  {{
   "task": "",
   "owner": "",
   "deadline": ""
  }}
 ]
}}

Transcript:
{transcript}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    output = response.choices[0].message.content

    # Clean possible markdown JSON formatting
    cleaned_output = re.sub(r"```json|```", "", output).strip()

    # Convert JSON string -> Python dictionary
    try:
        parsed_output = json.loads(cleaned_output)
    except json.JSONDecodeError:
        parsed_output = {
            "decisions": [],
            "action_items": []
        }

    return parsed_output