# 🤖 Support Ticket Triage Agent with RAG & Escalation

<p align="center">
  <strong>An AI-powered customer support automation system built with FastAPI, PostgreSQL, FAISS, and Ollama.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql" />
  <img src="https://img.shields.io/badge/FAISS-Vector_Search-green" />
  <img src="https://img.shields.io/badge/Ollama-Llama%203.2-orange?logo=ollama" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📌 Overview

Customer support teams handle large volumes of tickets every day. Manually classifying complaints, searching for solutions, and preparing responses can be time-consuming.

The **Support Ticket Triage Agent** automates the initial customer support workflow using Retrieval-Augmented Generation (RAG) and a Large Language Model (LLM).

The system classifies incoming tickets, retrieves relevant information from a predefined FAQ knowledge base, generates context-based responses using Ollama, and identifies tickets that require human intervention.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🎫 Ticket Management | Create, retrieve, and update customer support tickets |
| 🧠 Ticket Classification | Automatically identifies category, priority, and sentiment |
| 🔍 Semantic Search | Retrieves relevant FAQs using Sentence Transformers and FAISS |
| 🤖 LLM Response Generation | Generates responses using Llama 3.2 (1B) through Ollama |
| 🚨 Intelligent Escalation | Flags sensitive, negative, and low-confidence tickets |
| 👨‍💻 Human Review | Allows support staff to approve or reject AI-generated responses |
| 🗄️ Persistent Storage | Stores tickets and review information in PostgreSQL |
| 📊 Evaluation | Measures classification, escalation, retrieval, and LLM response quality |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Customer Submits Ticket] --> B[FastAPI Backend]
    B --> C[Ticket Classification]
    C --> D[RAG Retrieval]
    D --> E[Sentence Transformer Embeddings]
    E --> F[FAISS Vector Search]
    F --> G{Relevant FAQ Found?}
    G -->|Yes| H[Ollama - Llama 3.2 1B]
    G -->|No| J[Human Review / Escalation]
    H --> I[AI Generated Response]
    I --> K[PostgreSQL Database]
    J --> K
    K --> L[Ticket Management and Review APIs]
```

## ⚙️ How It Works

**1. Ticket Submission**

A customer submits a support ticket containing a subject, message, and customer ID.

**2. Ticket Classification**

The system analyzes the ticket and identifies:
- Category: Billing, Subscription, Account, Technical, or General.
- Priority: Normal or High.
- Sentiment: Positive, Neutral, or Negative.
- Escalation requirement.

**3. Knowledge Retrieval using RAG**

The customer's query is converted into numerical embeddings using the `all-MiniLM-L6-v2` Sentence Transformer model.

FAISS performs similarity search against the FAQ knowledge base to retrieve the most relevant information.

**4. Confidence Evaluation**

The retrieved FAQ is evaluated using a similarity threshold.

If the retrieved information is insufficient, the system avoids generating an unsupported answer and flags the ticket for human review.

**5. LLM-Based Response Generation**

When relevant FAQ information is available, Ollama runs the Llama 3.2 (1B) model to generate a customer-facing response using the retrieved FAQ as context.

**6. Database Storage**

Ticket information, classification results, and generated responses are stored in PostgreSQL.

**7. Human Review and Escalation**

Support staff can retrieve pending tickets and approve or reject AI-generated responses.

Ticket status can also be updated to New, In Progress, or Resolved.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Sentence Transformers | Text embedding generation |
| FAISS | Vector similarity search |
| Ollama | Local LLM inference |
| Llama 3.2 (1B) | AI response generation |
| Scikit-learn | Model evaluation metrics |
| Uvicorn | ASGI server |
| python-dotenv | Environment configuration |

## 🔌 API Endpoints

The application exposes REST APIs for ticket processing and management.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/tickets` | Submit and process a ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a specific ticket |
| PUT | `/tickets/{ticket_id}/status` | Update ticket status |
| GET | `/tickets/escalated` | Retrieve escalated tickets |
| GET | `/tickets/pending-review` | Retrieve tickets awaiting human review |
| PUT | `/tickets/{ticket_id}/review` | Approve or reject an AI response |

### Interactive API Documentation

FastAPI automatically provides Swagger UI for testing the endpoints.

After starting the application, visit:

`http://127.0.0.1:8000/docs`

## 📊 Evaluation Results

The system was evaluated using manually labelled datasets.

### 1. Ticket Classification

| Metric | Score |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1 Score | 100% |

Test samples: **10**

### 2. Escalation Evaluation

| Metric | Score |
|---|---:|
| Precision | 100% |
| Recall | 100% |
| F1 Score | 100% |

Test samples: **10**

### 3. RAG Retrieval Evaluation

| Metric | Result |
|---|---:|
| Correct FAQ Retrieved | 9 / 9 |
| Recall@1 | 100% |

### 4. LLM Response Evaluation

| Metric | Result |
|---|---:|
| Faithfulness | 100% |
| Relevance | 100% |

Test samples: **5**

**Evaluation Note:** These results are preliminary and based on small, manually labelled test datasets. They demonstrate performance on the selected test cases and do not guarantee equivalent performance on real-world customer support data.

## 📁 Project Structure

```text
support-ticket-agent/
│
├── knowledge_base/
│   └── faq.txt
│
├── main.py
├── database.py
├── models.py
├── init_db.py
├── test_db.py
├── rag.py
├── llm.py
├── knowledge_base.py
│
├── evaluation.py
├── evaluation_dataset.csv
├── llm_evaluation.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x
- PostgreSQL
- Ollama
- Git (optional for cloning the repository)

### 1. Clone the Repository

```bash
git clone https://github.com/sainasio0204-debug/support-ticket-agent.git
cd support-ticket-agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE support_ticket_db;
```

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/support_ticket_db
```

Replace the placeholders with your PostgreSQL credentials.

### 5. Initialize Database Tables

```bash
python init_db.py
```

### 6. Set Up Ollama

Download and install Ollama, then pull the model:

```bash
ollama pull llama3.2:1b
```

Make sure the Ollama service is running.

### 7. Start the FastAPI Application

```bash
uvicorn main:app --reload
```

### 8. Access the Application

Open the interactive API documentation:

`http://127.0.0.1:8000/docs`

## 🧪 Running Evaluation

To evaluate ticket classification, escalation, RAG retrieval, and LLM response generation:

```bash
python evaluation.py
```

The evaluation datasets are provided in:

- `evaluation_dataset.csv`
- `llm_evaluation.csv`

## 🔐 Security and Configuration

- Database credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- The virtual environment and temporary Python cache files are excluded from GitHub.
- The project uses PostgreSQL for persistent ticket storage.

## 🔮 Future Improvements

- Authentication and role-based access control for support staff.
- More advanced ticket classification using trained machine learning models.
- Larger evaluation datasets and automated LLM evaluation.
- Improved escalation policies and confidence calibration.
- Monitoring and analytics dashboard for support operations.

## 👩‍💻 Author

**Saina**

B.Tech Information Technology

KIIT University

---

<p align="center">
  <strong>Built with Python, RAG, LLMs, and a focus on practical AI automation.</strong>
</p>
