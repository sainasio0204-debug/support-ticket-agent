# Support Ticket Triage Agent with RAG and Escalation

An AI-powered customer support ticket management system that automatically classifies customer complaints, retrieves relevant solutions from a knowledge base, generates responses using an LLM, and identifies tickets that require human support.

## Project Overview

Customer support teams receive many tickets every day. Manually reviewing and responding to each ticket takes time.

This project automates the initial support process using:

- **Ticket Classification:** Identifies ticket category, priority, and customer sentiment.
- **RAG (Retrieval-Augmented Generation):** Retrieves relevant answers from a predefined FAQ knowledge base.
- **LLM Response Generation:** Uses Ollama with Llama 3.2 (1B) to generate customer support responses based on retrieved FAQs.
- **Escalation:** Flags tickets that require human support.
- **Human Review:** Allows support staff to approve or reject AI-generated responses.
- **PostgreSQL Database:** Stores tickets, AI responses, and review statuses.


## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API development |
| PostgreSQL | Database for storing support tickets |
| SQLAlchemy | Database interaction and ORM |
| Sentence Transformers | Converts FAQ text into embeddings |
| FAISS | Retrieves relevant FAQ information |
| Ollama (Llama 3.2 1B) | Local LLM for generating support responses |
| Scikit-learn | Evaluating classification and escalation |
| Pandas / CSV | Managing evaluation datasets |
| Uvicorn | Running the FastAPI application |
| python-dotenv | Managing environment variables |


## System Workflow

1. **Ticket Submission:** A customer submits a support ticket containing a subject, message, and customer ID.

2. **Ticket Classification:** The system identifies the ticket's category, priority, sentiment, and whether escalation is required.

3. **FAQ Retrieval (RAG):** The customer's query is converted into an embedding using Sentence Transformers. FAISS searches the knowledge base to find the most relevant FAQ.

4. **Confidence Check:** The retrieved FAQ is checked against a similarity threshold. If the information is insufficient, the ticket is flagged for human review.

5. **LLM Response Generation:** If relevant FAQ information is available, Ollama runs Llama 3.2 (1B) to generate a response using the retrieved FAQ as context.

6. **Ticket Storage:** Ticket details, classification results, retrieved information, and AI-generated responses are stored in PostgreSQL.

7. **Human Review:** Support staff can view pending responses and approve or reject them.

8. **Ticket Management:** Support staff can update ticket status to New, In Progress, or Resolved.


## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the API is running |
| POST | `/tickets` | Creates and processes a new support ticket |
| GET | `/tickets` | Retrieves all support tickets |
| GET | `/tickets/{ticket_id}` | Retrieves a specific ticket |
| PUT | `/tickets/{ticket_id}/status` | Updates ticket status |
| GET | `/tickets/escalated` | Retrieves escalated tickets |
| GET | `/tickets/pending-review` | Retrieves tickets awaiting human review |
| PUT | `/tickets/{ticket_id}/review` | Approves or rejects an AI-generated response |

### API Documentation

FastAPI provides interactive API documentation through Swagger UI.

After starting the application, visit:

`http://127.0.0.1:8000/docs`


## Evaluation Results

The project was evaluated using manually labelled test datasets.

### 1. Ticket Classification

| Metric | Result |
|---|---:|
| Accuracy | 100% |
| Weighted Precision | 100% |
| Weighted Recall | 100% |
| Weighted F1 Score | 100% |

Test samples: 10

### 2. Escalation Evaluation

| Metric | Result |
|---|---:|
| Precision | 100% |
| Recall | 100% |
| F1 Score | 100% |

Test samples: 10

### 3. RAG Retrieval Evaluation

| Metric | Result |
|---|---:|
| Recall@1 | 100% |
| Correct FAQ Retrieved | 9 out of 9 |

### 4. LLM Response Evaluation

| Metric | Result |
|---|---:|
| Faithfulness | 100% |
| Relevance | 100% |

Test samples: 5

**Note:** These are preliminary results from small, manually labelled datasets. They demonstrate the system's performance on the selected test cases and should not be interpreted as guaranteed real-world accuracy.


## Installation and Setup

### Prerequisites

Make sure you have installed:

- Python
- PostgreSQL
- Ollama
- Git

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd support-ticket-agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project directory and configure your PostgreSQL connection using:

```env
DATABASE_URL=your_postgresql_connection_string
```

### 5. Start PostgreSQL

Make sure your PostgreSQL server is running and the `support_ticket_db` database exists.

### 6. Start Ollama

Download the required model if it is not already installed:

```bash
ollama pull llama3.2:1b
```

### 7. Run the Application

```bash
uvicorn main:app --reload
```

### 8. Open API Documentation

Visit:

http://127.0.0.1:8000/docs
