import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from google import genai
client=genai.Client(api_key=GEMINI_API_KEY)

def modify_tone(user_prompt):
    response=client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=user_prompt
    )
    return response

user_prompt="Translate its tone to formal: 'Knowledge is power.'"
output=modify_tone(user_prompt)
print(output.text)