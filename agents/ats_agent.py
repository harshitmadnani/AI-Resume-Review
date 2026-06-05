from dotenv import load_dotenv
from graph.state import ResumeState
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def ats_agent(state: ResumeState):

    print("\n===== ATS AGENT STATE =====")
    print(state)

    resume = state["cleaned_resume_text"]
    prompt = f"""
You are an ATS Resume Evaluator.

Return ONLY valid JSON.

Format:

{{
    "ats_score": 0,
    "missing_keywords": [
        "...",
        "..."
    ],
    "weaknesses": [
        "...",
        "..."
    ],
    "suggestions": [
        "...",
        "..."
    ]
}}

Rules:
- ATS score must be between 0 and 100
- Maximum 5 missing keywords
- Maximum 5 weaknesses
- Maximum 5 suggestions
- No markdown
- No explanation outside JSON

Resume:

{resume}
"""

    response = llm.invoke(prompt)

    update = {
        "ats_report": response.content
    }

    print("\n===== ATS UPDATE =====")
    print(update)



    return update