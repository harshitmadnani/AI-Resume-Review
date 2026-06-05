from dotenv import load_dotenv
from graph.state import ResumeState
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def interview_agent(state: ResumeState):

    print("\n===== INTERVIEW AGENT =====")

    resume = state["cleaned_resume_text"]

    prompt = f"""
    You are a Senior Technical Interviewer.

    Based on the resume generate:

    5 Technical Questions

    5 Behavioral Questions

    3 Project-Based Questions

    Keep questions concise.

    Resume:

    {resume}
    """

    response = llm.invoke(prompt)

    return {
        "interview_questions": response.content
    }