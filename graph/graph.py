from langgraph.graph import StateGraph
from langgraph.graph import START, END

from graph.state import ResumeState

from agents.parser_agent import parser_agent
from agents.cleaner_agent import cleaner_agent
from agents.analyzer_agent import analyzer_agent
from agents.ats_agent import ats_agent
from agents.interview_agent import interview_agent
from agents.report_agent import report_agent
from agents.guardrail_agent import guardrail_agent


builder = StateGraph(ResumeState)

# ==========================
# Nodes
# ==========================

builder.add_node(
    "parser",
    parser_agent
)

builder.add_node(
    "guardrail",
    guardrail_agent
)

builder.add_node(
    "cleaner",
    cleaner_agent
)

builder.add_node(
    "analyzer",
    analyzer_agent
)

builder.add_node(
    "ats",
    ats_agent
)

builder.add_node(
    "interview",
    interview_agent
)

builder.add_node(
    "report",
    report_agent
)

# ==========================
# Edges
# ==========================

builder.add_edge(
    START,
    "parser"
)

builder.add_edge(
    "parser",
    "guardrail"
)

# Parallel Execution (Fan-Out)

builder.add_edge(
    "guardrail",
    "cleaner"
)

builder.add_edge(
    "cleaner",
    "analyzer"
)

builder.add_edge(
    "cleaner",
    "ats"
)
builder.add_edge(
    "cleaner",
    "interview"
)

# Fan-In

builder.add_edge(
    "analyzer",
    "report"
)

builder.add_edge(
    "ats",
    "report"
)

builder.add_edge(
    "interview",
    "report"
)

builder.add_edge(
    "report",
    END
)

graph = builder.compile(
    name="AI Resume Reviewer Workflow"
)