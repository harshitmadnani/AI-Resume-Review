from dotenv import load_dotenv
from graph import state
from graph.state import ResumeState
from langchain_openai import ChatOpenAI
import os

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

def analyzer_agent(state: ResumeState):

   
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
    print("\n===== LANGSMITH CHECK =====")
    print("TRACING:", os.getenv("LANGCHAIN_TRACING_V2"))
    print("PROJECT:", os.getenv("LANGCHAIN_PROJECT"))
    print("API KEY EXISTS:", bool(os.getenv("LANGCHAIN_API_KEY")))
    print("\n===== CURRENT STATE =====")

    response = llm.invoke(prompt)
    print("LLM CALL COMPLETED")

    return {
        "analysis": response.content
    }