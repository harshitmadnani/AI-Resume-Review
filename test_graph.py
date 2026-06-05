from graph.graph import graph

result = graph.invoke(
    {
        "pdf_path": "resume.pdf",

        "resume_text": "",
        
        "cleaned_resume_text": "",

        "analysis": "",

        "interview_questions": "",  
        "ats_report": "",

        "final_report": ""
    }
)

print("\n===== FINAL REPORT =====\n")

print(result["final_report"])