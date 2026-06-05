from graph.state import ResumeState


def report_agent(state: ResumeState):

    print("\n===== REPORT AGENT STATE =====")

    report = f"""
# Resume Analysis Report

## Resume Analysis

{state["analysis"]}


## ATS Analysis

{state["ats_report"]}

## Interview Preparation

{state["interview_questions"]}

"""

    return {
        "final_report": report
    }