
from pathlib import Path

# Find the main project folder
ROOT = Path(__file__).resolve().parent

# Locate the FAQ text file
FAQ_PATH = ROOT / "knowledge_base" / "support_faq.txt"


def load_faqs():
    # Read the complete FAQ file
    text = FAQ_PATH.read_text(encoding="utf-8")

    # Split the text whenever there is a blank line
    chunks = [
        chunk.strip()
        for chunk in text.split("\n\n")
        if chunk.strip()
    ]

    return chunks


if __name__ == "__main__":
    faqs = load_faqs()

    print(f"Loaded {len(faqs)} FAQ entries.\n")

    for number, faq in enumerate(faqs, start=1):
        print(f"--- FAQ {number} ---")
        print(faq)
        print()
