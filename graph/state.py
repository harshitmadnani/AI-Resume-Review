from typing_extensions import TypedDict

# State is the shared memory.
# Read State
# ↓
# Do Work
# ↓
# Update State
class ResumeState(TypedDict):

    pdf_path: str

    resume_text: str

    cleaned_resume_text: str

    analysis: str

    ats_report: str

    interview_questions: str

    final_report: str

    pii_report: str