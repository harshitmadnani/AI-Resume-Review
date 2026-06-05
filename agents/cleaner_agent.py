import re

from graph.state import ResumeState


def cleaner_agent(state: ResumeState):

    print("\n===== CLEANER AGENT =====")

    text = state["resume_text"]

    original_length = len(text)

    cleaned_lines = []

    for line in text.split("\n"):

        line = line.strip()

        # Handle spaced characters
        if re.fullmatch(r"(?:[A-Za-z]\s+){2,}[A-Za-z]", line):

            words = line.split()

            merged = "".join(words)

            cleaned_lines.append(merged)

        else:
            cleaned_lines.append(line)

    text = "\n".join(cleaned_lines)

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    text = text[:3000]

    print(f"Original Length: {original_length}")
    print(f"Cleaned Length: {len(text)}")

    return {
        "cleaned_resume_text": text
    }