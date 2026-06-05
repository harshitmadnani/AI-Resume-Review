from dotenv import load_dotenv
from graph import state
from graph.state import ResumeState
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

def analyzer_agent(state: ResumeState):
    print("\n===== CURRENT STATE =====")
    print(state)
    resume = state["cleaned_resume_text"]
    prompt = f"""
    You are a resume analyzer.

    Return ONLY valid JSON.

    Format:

    {{
        "strengths": [
            "...",
            "..."
        ],
        "weaknesses": [
            "...",
            "..."
        ],
        "missing_skills": [
            "...",
            "..."
        ],
        "overall_assessment": "..."
    }}

    Rules:
    - Maximum 5 strengths
    - Maximum 5 weaknesses
    - Maximum 5 missing skills
    - Keep overall assessment under 50 words
    - No markdown
    - No explanation outside JSON

    Resume:

    {resume}
    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }