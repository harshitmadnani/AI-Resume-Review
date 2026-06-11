from pypdf import PdfReader
from graph.state import ResumeState


MAX_PAGES = 10
MIN_CHARS = 100


def parser_agent(state: ResumeState):

    print("\n===== PARSER AGENT =====")

    pdf_path = state["pdf_path"]

    print(f"Reading PDF: {pdf_path}")

    try:

        reader = PdfReader(pdf_path)

    except Exception as e:

        raise ValueError(
            f"Invalid or corrupted PDF: {e}"
        )

    # Page Count Check

    if len(reader.pages) > MAX_PAGES:

        raise ValueError(
            f"Resume exceeds {MAX_PAGES} pages."
        )

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    # Empty Resume Check

    if len(text.strip()) < MIN_CHARS:

        raise ValueError(
            "No meaningful text extracted from PDF."
        )

    print(
        f"Extracted {len(text)} characters"
    )

    return {
        "resume_text": text
    }