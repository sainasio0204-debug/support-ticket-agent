
from pathlib import Path
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# 1. Locate the FAQ file
FAQ_FILE = Path(__file__).parent / "knowledge_base" / "faq.txt"

# 2. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 3. Read FAQ content
def load_faqs():
    with open(FAQ_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    faqs = content.split("\n\n")
    return [faq.strip() for faq in faqs if faq.strip()]


# 4. Convert FAQs into embeddings
def create_embeddings():
    faqs = load_faqs()

    embeddings = model.encode(faqs)

    embeddings = np.array(embeddings).astype("float32")

    # 5. Create FAISS search index
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return faqs, index


# 6. Build the knowledge base
faqs, index = create_embeddings()
SIMILARITY_THRESHOLD = 1.1

print("Knowledge base loaded successfully!")
print("Total FAQ chunks:", len(faqs))



def search_faq(question: str, top_k: int = 1, return_scores: bool = False):
    question_embedding = model.encode([question])
    question_embedding = np.array(question_embedding).astype("float32")

    distances, indices = index.search(question_embedding, top_k)

    results = []

    for idx in indices[0]:
        if idx != -1:
            results.append(faqs[idx])

    if return_scores:
        return results, distances[0].tolist()

    return results




if __name__ == "__main__":
    test_questions = [
        "My application keeps crashing.",
        "I forgot my password. How can I reset it?",
        "I want to change my subscription plan."
    ]

    for question in test_questions:
        results, scores = search_faq(question, return_scores=True)

        print("\nCustomer Question:", question)
        print("Closest FAQ:", results[0] if results else "No FAQ found")
        print("FAISS Distance:", scores[0] if scores else "No score")

test_questions = [
    "I want to change my subscription plan."
]

for question in test_questions:
    results, distances = search_faq(
        question,
        return_scores=True
    )

    print("\nQuestion:", question)
    print("Matched FAQ:", results[0] if results else "No match")
    print("Distance:", distances[0] if distances else "No distance")

    if distances and distances[0] <= SIMILARITY_THRESHOLD:
        print("RAG Decision: Accept")
    else:
        print("RAG Decision: Reject")