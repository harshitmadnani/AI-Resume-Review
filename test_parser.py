from agents.parser_agent import parser_agent


state = {
    "pdf_path": "resume.pdf",

    "resume_text": "",

    "analysis": "",

    "ats_report": "",

    "final_report": ""
}

result = parser_agent(state)

print("\n===== EXTRACTED TEXT =====\n")

print(result["resume_text"][:1000])