from pypdf import PdfReader

from graph.state import ResumeState


def parser_agent(state: ResumeState):

    print("\n===== PARSER AGENT =====")

    pdf_path = state["pdf_path"]

    print(f"Reading PDF: {pdf_path}")

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    print(f"Extracted {len(text)} characters")

    return {
        "resume_text": text
    }