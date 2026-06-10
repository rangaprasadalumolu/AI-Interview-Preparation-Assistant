import google.generativeai as genai
import json
import re

from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(
    api_key=os.getenv("YOUR_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume and return ONLY JSON.

    {{
    "ats_score": 85,
    "skills_found": [],
    "missing_skills": [],
    "resume_summary": "",
    "technical_questions": [
    {{
        "question": "",
        "answer": ""
    }}
    ],
    "hr_questions": [
    {{
        "question": "",
        "answer": ""
    }}
    ]
    }}

    Rules:
    1. Generate 5 technical questions and answers.
    2. Generate 5 HR questions and answers.
    3. Answers should be only 3-4 lines.
    4. Answers should sound like a real candidate speaking in an interview.
    5. Avoid AI-style explanations.
    6. Use first-person language like "I worked on...", "I implemented...", "I learned...".
    7. Keep answers simple and natural.

    Resume:
    {resume_text}
    """

    response = model.generate_content(prompt)

    text = response.text

    print("========== GEMINI RESPONSE ==========")
    print(text)

    try:

        text = re.sub(r"```json", "", text)
        text = re.sub(r"```", "", text)
        text = text.strip()

        data = json.loads(text)

        return data

    except Exception as e:

        print("JSON ERROR:", e)

        return {
            "ats_score": 0,
            "skills_found": [],
            "missing_skills": [],
            "resume_summary": "Unable to parse response",
            "technical_questions": [],
            "hr_questions": []
        }