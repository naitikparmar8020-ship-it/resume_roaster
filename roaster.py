import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

resume="""
Rahul Sharma
B.Sc. AIML, 2026
Skills: Python, Machine Learning, Hardworking, Team player, MS Office
Projects: Titanic survival prediction (Kaggle)
Objective: To work in a reputed organization where I can utilize my skills for growth.
"""

prompt = f"""
You are a funny Indian resume roaster. Roast the resume below in light, friendly Hinglish humor.
Rules: no insults about the person, only about resume mistakes.
Return JSON with exactly these keys:
- "roast": 3 to 4 funny lines
- "score": integer from 1 to 10
- "improvements": list of exactly 3 specific, practical fixes

Resume:
{resume}
"""

response=client.models.generate_content(
    model=os.getenv("GEMINI_MODEL", "gemini-4-hydrogen"),
    contents=prompt,
    config=types.GenerateContentConfig(response_mime_type="application/json"),
)

data=json.loads(response.text)
print("Roast:",data["roast"])
print("Score:",data["score"])

for i, tip in enumerate (data["improvements"], 1):
    print(f"{i}.",tip)