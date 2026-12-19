# SmartFactory 360 – Supply Chain Intelligence using RAG

An AI-powered, role-based Retrieval-Augmented Generation (RAG) system designed to provide intelligent access to manufacturing and supply chain information.

## Project Overview

SmartFactory 360 uses Generative AI and Retrieval-Augmented Generation to help users retrieve relevant information from manufacturing and supply chain documents.

The system organizes information based on user roles and supports more relevant, context-aware responses.

## Key Features

- **Role-Based Access:** Organizes information for Admin, Inventory, Management, Procurement, and Supplier roles.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant document content before generating answers.
- **Vector Search:** Uses FAISS for similarity-based document retrieval.
- **Document Ingestion:** Processes role-specific supply chain documents.
- **AI-Powered Chat:** Answers questions using retrieved context.
- **Analytics:** Includes analytics-related functionality.
- **Access Control:** Includes authentication and permission management modules.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Generative AI | Gemini / Groq integrations |
| RAG | Retrieval-Augmented Generation |
| Vector Database | FAISS |
| Data Processing | Pandas |
| Backend | Python API |
| Document Storage | Text documents and CSV dataset |

## Project Structure

```text
SUPPLY-CHAIN-RAG/
│
├── api.py
├── create_vectorstore.py
├── rag_chat.py
├── rag_pipeline.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── manufacture cleaned set.csv
│
├── documents/
│   ├── admin/
│   ├── inventory/
│   ├── management/
│   ├── procurement/
│   └── supplier/
│
├── src/
│   ├── analytics.py
│   ├── api.py
│   ├── auth.py
│   ├── chatbot.py
│   ├── create_vectorstore.py
│   ├── ingest.py
│   ├── inspect_data.py
│   ├── permissions.py
│   ├── prepare_documents.py
│   ├── rag_engine.py
│   └── rag_pipeline.py
│
└── tests/
    └── test scripts are maintained in the root directory
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/madhuchandana-singareddy/SmartFactory-360.git
```

### 2. Open the Project

```bash
cd SmartFactory-360
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file in the project root and add the API key required by your configured AI provider.

Do not upload API keys or secrets to GitHub.

### 6. Run the Application

Generate the vector store and start the API using the entry points configured in the project:

```bash
python create_vectorstore.py
python api.py
```

Check the source configuration for the required environment variables and API startup settings.

## Role-Based Document Categories

| Role | Document Category |
|---|---|
| Admin | Administrative guides |
| Inventory | Inventory guides |
| Management | Management guides |
| Procurement | Procurement guides |
| Supplier | Supplier guides |

## Testing

The repository includes test scripts for:

- Gemini integration
- Groq integration
- Role-Based Access Control (RBAC)

Example:

```bash
python test_rbac.py
```

## Project Objectives

- Improve access to manufacturing and supply chain knowledge.
- Provide role-specific information retrieval.
- Reduce manual document searching.
- Generate context-aware AI responses.
- Explore practical applications of Generative AI and RAG.

## Future Enhancements

- Improve retrieval accuracy and evaluation.
- Add advanced agentic AI workflows.
- Enhance analytics and reporting.
- Integrate scalable vector storage.
- Improve authentication and deployment.

## Author

**Madhuchandana Singareddy**

B.Tech – Electronics and Communication Engineering

GitHub: https://github.com/madhuchandana-singareddy

---

*SmartFactory 360 – Making Supply Chain Information Intelligent with Generative AI and RAG.*
