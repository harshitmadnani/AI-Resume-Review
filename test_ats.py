from agents.ats_agent import ats_agent

sample_state = {
    "resume_text": """
    Harshit Madnani

    Skills:
    Python
    JavaScript
    Svelte
    LangChain

    Experience:
    5 Years Software Engineer
    """,

    "analysis": "",
    "ats_report": "",
    "final_report": ""
}

result = ats_agent(sample_state)

print(result)