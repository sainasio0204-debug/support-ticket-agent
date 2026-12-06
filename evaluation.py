
import csv
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from main import classify_ticket
from rag import search_faq, SIMILARITY_THRESHOLD
from llm import generate_response


def evaluate_classification():

    actual_categories = []
    predicted_categories = []

    actual_escalations = []
    predicted_escalations = []

    with open("evaluation_dataset.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:

            # Expected results from dataset
            actual_categories.append(row["expected_category"])

            actual_escalations.append(
                row["expected_escalate"].lower() == "true"
            )

            # Predictions from our classifier
            prediction = classify_ticket(
                row["subject"],
                row["message"]
            )

            predicted_categories.append(prediction["category"])
            predicted_escalations.append(prediction["escalate"])

    # Category evaluation
    print("\n===== TICKET CLASSIFICATION =====")

    print(
        "Accuracy:",
        round(accuracy_score(actual_categories, predicted_categories), 3)
    )

    print(
        "Precision:",
        round(precision_score(
            actual_categories,
            predicted_categories,
            average="weighted",
            zero_division=0
        ), 3)
    )

    print(
        "Recall:",
        round(recall_score(
            actual_categories,
            predicted_categories,
            average="weighted",
            zero_division=0
        ), 3)
    )

    print(
        "F1 Score:",
        round(f1_score(
            actual_categories,
            predicted_categories,
            average="weighted",
            zero_division=0
        ), 3)
    )

    # Escalation evaluation
    print("\n===== ESCALATION EVALUATION =====")

    print(
        "Precision:",
        round(precision_score(
            actual_escalations,
            predicted_escalations,
            zero_division=0
        ), 3)
    )

    print(
        "Recall:",
        round(recall_score(
            actual_escalations,
            predicted_escalations,
            zero_division=0
        ), 3)
    )

    print(
        "F1 Score:",
        round(f1_score(
            actual_escalations,
            predicted_escalations,
            zero_division=0
        ), 3)
    )


def evaluate_rag_retrieval():

    total = 0
    correct = 0

    with open("evaluation_dataset.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:

            expected_faq = row["expected_faq"].strip()

            # Skip tickets that have no matching FAQ
            if expected_faq.lower() == "none":
                continue

            question = f'{row["subject"]} {row["message"]}'

            retrieved_faqs = search_faq(question, top_k=1)

            total += 1

            if retrieved_faqs and expected_faq.lower() in retrieved_faqs[0].lower():
                correct += 1

    recall_at_1 = correct / total if total > 0 else 0

    print("\n===== RAG RETRIEVAL EVALUATION =====")
    print("Total evaluated questions:", total)
    print("Correct FAQ retrieved:", correct)
    print("Recall@1:", round(recall_at_1, 3))



def generate_llm_test_responses():

    test_questions = [
        "My application crashes whenever I open it",
        "I forgot my password and need to reset it",
        "I cannot log in to my account",
        "My payment failed but money was deducted",
        "I have not received my refund"
    ]

    print("\n===== LLM RESPONSE EVALUATION =====")

    for question in test_questions:

        relevant_faqs, distances = search_faq(
            question,
            top_k=1,
            return_scores=True
        )

        print("\nCustomer Question:", question)

        if relevant_faqs and distances[0] <= SIMILARITY_THRESHOLD:
            response = generate_response(question, relevant_faqs)
            print("Retrieved FAQ:", relevant_faqs[0].split("\n")[0])
            print("AI Response:", response)
        else:
            print("No sufficiently relevant FAQ found.")





if __name__ == "__main__":
    evaluate_classification()
    evaluate_rag_retrieval()
    generate_llm_test_responses()