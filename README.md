# SmartFactory 360 – Supply Chain Intelligence using RAG

An AI-powered, role-based Retrieval-Augmented Generation (RAG) system for accessing manufacturing and supply chain information.

## 1. Project Overview

SmartFactory 360 uses Generative AI and Retrieval-Augmented Generation to retrieve relevant supply chain records and generate answers based on retrieved context.

The system supports role-based document preparation, hybrid retrieval, vector search, and AI-powered question answering.

## 2. Key Features

- **Role-Based Retrieval:** Supports Admin, Inventory Manager, Procurement Manager, and Supply Chain Manager queries.
- **RAG Pipeline:** Retrieves relevant records before generating answers.
- **Vector Search:** Uses FAISS for semantic retrieval.
- **Hybrid Retrieval:** Combines FAISS MMR and BM25 retrieval.
- **Query Rewriting:** Rewrites user questions into search-friendly queries.
- **AI Answer Generation:** Uses Groq-powered language models.
- **Data Processing:** Uses Pandas to process supply chain CSV records.
- **Access Control:** Includes authentication and role permission modules.

## 3. Technology Stack

| Category | Technology |
|---|---|
| Programming | Python |
| Data Processing | Pandas |
| Generative AI | Groq |
| Language Model | openai/gpt-oss-120b |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Retrieval | FAISS MMR and BM25 |
| RAG Framework | LangChain |
| Configuration | Python dotenv |

## 4. Dataset and Document Preparation

The project uses a manufacturing supply chain dataset.

| Metric | Actual value |
|---|---:|
| Total CSV records | 200,000 |
| CSV columns | 52 |
| Low-stock records in full dataset | 10,094 |
| Normal-stock records in full dataset | 189,906 |
| Prepared records per role | 11,094 |
| Role categories | 6 |
| Total role-based documents | 66,564 |

The document preparation pipeline includes all 10,094 low-stock records and the first 1,000 normal-stock records.

Documents are generated separately for each role using role-specific fields.

### Role-based document counts

| Role | Documents |
|---|---:|
| Admin | 11,094 |
| Management | 11,094 |
| Supply Chain Manager | 11,094 |
| Inventory Manager | 11,094 |
| Procurement Manager | 11,094 |
| Supplier Manager | 11,094 |
| **Total** | **66,564** |

## 5. RAG Architecture

The system follows this workflow:

1. Load the supply chain CSV dataset.
2. Prepare role-specific documents.
3. Generate embeddings using Sentence Transformers.
4. Store embeddings in FAISS.
5. Rewrite the user's question.
6. Retrieve relevant documents using FAISS MMR and BM25.
7. Apply role-specific retrieval.
8. Send retrieved context to the language model.
9. Generate an answer based on the available records.

### Retrieval configuration

- Embedding model: all-MiniLM-L6-v2
- FAISS MMR: k=3, fetch_k=10
- BM25: k=5
- Maximum unique context documents: 5
- Role-based vector index size: 148.53 MB

### Document splitting and chunking

The role-based preparation pipeline creates one document per product record for each applicable role. It does not configure a fixed token-based chunk size or overlap.

Therefore, fixed token chunk size and overlap are not configured in the current implementation.

## 6. Week 4 – Actual RAG Evaluation

A Python evaluation script was developed to execute 10 questions against the local RAG pipeline.

**Evaluation script:** `evaluate_rag.py`

**Generated reports:**
- `WEEK4_RAG_EVALUATION.md`
- `evaluation_results.json`

### Evaluation summary

| Metric | Result |
|---|---:|
| Questions executed | 10 |
| Passed | 8 |
| Failed | 2 |
| Errors | 0 |
| Pass rate | 80% |

### Actual test results

| Test | Role | Question type | Expected result | Verdict |
|---|---|---|---|---|
| 1 | Inventory Manager | Current stock – PRD0000001 | 660 | PASS |
| 2 | Inventory Manager | Reorder level – PRD0000002 | 176 | PASS |
| 3 | Inventory Manager | Safety stock – PRD0000003 | 109 | PASS |
| 4 | Procurement Manager | Supplier ID – PRD0000004 | SUP0201 | PASS |
| 5 | Procurement Manager | Supplier rating – PRD0000005 | 1.53 | PASS |
| 6 | Procurement Manager | Lead time – PRD0000006 | 64 days | PASS |
| 7 | Supply Chain Manager | Product category – PRD0000007 | Health | PASS |
| 8 | Inventory Manager | Nonexistent product ID | Refuse unavailable record | PASS |
| 9 | Admin | Total current stock | 1,000,224,180 | FAIL |
| 10 | Admin | Low-stock product count | 10,094 | FAIL |

### Failure analysis

**Test 9 – Dataset-wide stock total**

- Expected CSV total: 1,000,224,180.
- Actual RAG answer: 6,016 units.
- Cause: The retrieval pipeline returns only a limited number of relevant records. It cannot reliably calculate totals across the entire dataset using only the retrieved context.

**Test 10 – Low-stock count**

- Expected CSV count: 10,094.
- Actual RAG answer: 0.
- Cause: The retrieved documents did not provide the complete dataset required to calculate the low-stock count.

### Evaluation conclusion

The system successfully answered seven individual product-record questions across three roles and correctly refused a nonexistent product request.

The two aggregate tests exposed a limitation in the current top-k retrieval architecture. Dataset-wide calculations require a deterministic aggregation mechanism rather than relying only on retrieved documents and LLM-generated answers.

The evaluation results are recorded without hiding failed tests.

## 7. Project Structure

```text
SUPPLY-CHAIN-RAG/
|
|-- api.py
|-- create_vectorstore.py
|-- evaluate_rag.py
|-- rag_chat.py
|-- rag_pipeline.py
|-- requirements.txt
|-- README.md
|-- WEEK4_RAG_EVALUATION.md
|-- evaluation_results.json
|
|-- data/
|   |-- manufacture cleaned set.csv
|   |-- processed/
|   |-- role_vectorstore/
|
|-- src/
|   |-- analytics.py
|   |-- api.py
|   |-- auth.py
|   |-- chatbot.py
|   |-- create_vectorstore.py
|   |-- ingest.py
|   |-- inspect_data.py
|   |-- permissions.py
|   |-- prepare_documents.py
|   |-- rag_engine.py
|   |-- rag_pipeline.py
|
|-- tests/
```

Generated document and vector-index directories are excluded from Git using `.gitignore`.

## 8. Installation and Execution

### Clone the repository

```bash
git clone https://github.com/madhuchandana-singareddy/SmartFactory-360.git
cd SmartFactory-360
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload API keys or secrets to GitHub.

### Prepare documents and vector index

Follow the configured project pipeline:

```bash
python src/prepare_documents.py
python create_vectorstore.py
```

### Run evaluation

```bash
python evaluate_rag.py
```

### Run the application

```bash
python api.py
```

Check the relevant application entry point for its configured startup requirements.

## 9. Future Enhancements

- Add deterministic SQL or Pandas aggregation for dataset-wide questions.
- Improve retrieval accuracy for product IDs.
- Expand evaluation coverage across more roles and query types.
- Add configurable chunking and overlap if needed.
- Improve hallucination detection and answer validation.
- Add screenshots and a working application demo.
- Improve scalability and deployment.

## 10. Author

**Madhuchandana Singareddy**

B.Tech – Electronics and Communication Engineering

GitHub: https://github.com/madhuchandana-singareddy

Project Repository: https://github.com/madhuchandana-singareddy/SmartFactory-360

---

*SmartFactory 360 – Making Supply Chain Information Intelligent with Generative AI and RAG.*
