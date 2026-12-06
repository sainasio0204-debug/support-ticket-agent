
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"




def generate_response(question, relevant_faqs):

    if not relevant_faqs:
        return "Human support is required to resolve this issue."

    context = "\n\n".join(relevant_faqs)

    prompt = f"""
You are a customer support assistant.

Answer the customer's question using ONLY the FAQ information below.

FAQ Information:
{context}

Customer Question:
{question}


Rules:
1. Use only information from the provided FAQ.
2. Preserve all relevant troubleshooting steps.
3. Do not invent instructions, dates, policies, or contact details.
4. Do not assume the customer has already tried anything.
5. Output ONLY the answer text after "Answer:" in the FAQ.
6. Never include the FAQ title, FAQ question, or labels such as "Question:" and "Answer:".
7. Do not repeat or rephrase the customer's question.
8. Keep the response clear and concise.
9. If the FAQ does not answer the question, say human support is required.


Customer Support Response:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0
            }
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    answer = result["response"].strip()

    if "Answer:" in answer:
        answer = answer.split("Answer:", 1)[1].strip()

    return answer





if __name__ == "__main__":

    question = "My application keeps crashing. What should I do?"

    relevant_faqs = [
        """FAQ 5: Application Error
Question: The application crashes or shows an error.
Answer: Restart the application and check your internet connection.
If the error continues, record the error message, the action
that caused it, and the time it occurred. Send these details
to technical support."""
    ]

    answer = generate_response(question, relevant_faqs)

    print("\nCustomer Question:", question)
    print("\nAI Generated Response:")
    print(answer)
