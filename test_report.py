from agents.report_agent import report_agent

state = {
    "resume_text": "sample resume",
    "analysis": "This is analyzer output",
    "ats_report": "This is ATS output",
    "final_report": ""
}

result = report_agent(state)

print(result["final_report"])