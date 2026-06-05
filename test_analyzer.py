from agents.analyzer_agent import analyzer_agent

sample_state = {
    "resume_text": """
    Harshit Madnani

    Skills:
    Python
    JavaScript
    Svelte
    LangChain
    """,
    "analysis": "",
    "ats_report": "",
    "final_report": ""
}

result = analyzer_agent(sample_state)

print(result)