
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")


# Supported login roles and document roles
ROLE_MAP = {
    "Admin": "admin",
    "Supply Chain Manager": "supply_chain_manager",
    "Inventory Manager": "inventory_manager",
    "Procurement Manager": "procurement_manager"
}


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Load role-based FAISS database
vectorstore_path = BASE_DIR / "data" / "role_vectorstore"

if not vectorstore_path.exists():
    raise FileNotFoundError(
        f"Role-based FAISS database not found: {vectorstore_path}"
    )

vectorstore = FAISS.load_local(
    str(vectorstore_path),
    embeddings,
    allow_dangerous_deserialization=True
)


# Load documents and separate them by role
all_documents = list(vectorstore.docstore._dict.values())

documents_by_role = {}

for role_key in ROLE_MAP.values():
    documents_by_role[role_key] = [
        doc for doc in all_documents
        if doc.metadata.get("role") == role_key
    ]

    if not documents_by_role[role_key]:
        raise ValueError(
            f"No documents found for role: {role_key}"
        )

    print(
        f"{role_key}: {len(documents_by_role[role_key])} documents loaded",
        flush=True
    )


# Create separate BM25 retrievers for each role
bm25_retrievers = {}

for role_key, role_documents in documents_by_role.items():
    bm25_retrievers[role_key] = BM25Retriever.from_documents(
        role_documents,
        k=5
    )


# Initialize Groq
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)


# Query rewriting
rewrite_prompt = ChatPromptTemplate.from_template("""
You are a supply chain search query optimizer.

Rewrite the user's question into a short, clear
natural-language search query.

Do not generate SQL.
Do not generate Python code.
Do not change the original meaning.

Return only the rewritten search query.

Question: {question}
""")

rewrite_chain = rewrite_prompt | llm


# Answer generation
answer_prompt = ChatPromptTemplate.from_template("""
You are an AI Supply Chain Assistant.

Answer the user's question using only the provided context.

Rules:
1. Give clear and simple answers.
2. Do not invent product details or numbers.
3. For restocking, check whether current_stock is
   less than or equal to reorder_level.
4. Do not describe a product as low stock if its
   current_stock is greater than reorder_level.
5. If information is unavailable, say:
   "I could not find this information in the available records."

Context:
{context}

Question:
{question}

Answer:
""")

answer_chain = answer_prompt | llm


def extract_text(response):
    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        parts = []

        for item in content:
            if isinstance(item, str):
                parts.append(item)

            elif isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(item.get("text", ""))

        return " ".join(parts).strip()

    return str(content).strip()


def answer_question(question: str, role: str):

    # Identify the document access role
    role_key = ROLE_MAP.get(role)

    if not role_key:
        raise ValueError("Unsupported user role")

    # Get only this role's documents
    allowed_documents = documents_by_role[role_key]

    # Create a role-filtered FAISS retriever
    role_retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 3,
            "fetch_k": 10,
            "lambda_mult": 0.5,
            "filter": {"role": role_key}
        }
    )

    # Get this role's BM25 retriever
    role_bm25 = bm25_retrievers[role_key]

    # Rewrite question
    rewritten_response = rewrite_chain.invoke({
        "question": question
    })

    search_query = extract_text(rewritten_response)

    if not search_query:
        search_query = question

    # Role-filtered hybrid search
    mmr_results = role_retriever.invoke(search_query)
    bm25_results = role_bm25.invoke(search_query)

    combined_results = []
    seen_documents = set()

    for doc in mmr_results + bm25_results:
        if doc.metadata.get("role") != role_key:
            continue

        if doc.page_content not in seen_documents:
            combined_results.append(doc)
            seen_documents.add(doc.page_content)

    results = combined_results[:5]

    if not results:
        return {
            "answer": "I could not find relevant documents.",
            "rewritten_query": search_query,
            "sources": [],
            "role": role
        }

    # Prepare context only from allowed documents
    context = "\n\n".join(
        doc.page_content for doc in results
    )

    # Generate answer
    response = answer_chain.invoke({
        "context": context,
        "question": question
    })

    return {
        "answer": extract_text(response),
        "rewritten_query": search_query,
        "sources": [
            doc.page_content[:300]
            for doc in results
        ],
        "role": role,
        "mmr_results": len(mmr_results),
        "bm25_results": len(bm25_results),
        "hybrid_results": len(results)
    }
