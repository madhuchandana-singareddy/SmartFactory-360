
import os
import json
from pathlib import Path

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "processed" / "role_documents.jsonl"
output_path = BASE_DIR / "data" / "role_vectorstore"

if not file_path.exists():
    raise FileNotFoundError(f"File not found: {file_path}")

documents = []

print("Loading role-based documents...", flush=True)

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        item = json.loads(line)

        documents.append(
            Document(
                page_content=item["content"],
                metadata={
                    "role": item["role"],
                    "record_id": item["id"]
                }
            )
        )

print("Documents loaded:", len(documents), flush=True)

if not documents:
    raise ValueError("No role-based documents found!")

print("Loading embedding model...", flush=True)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

batch_size = 64
vectorstore = None

print("Creating role-based FAISS database...", flush=True)

for i in range(0, len(documents), batch_size):
    batch = documents[i:i + batch_size]

    if vectorstore is None:
        vectorstore = FAISS.from_documents(batch, embeddings)
    else:
        vectorstore.add_documents(batch)

    print(
        f"Processed {min(i + batch_size, len(documents))} / {len(documents)}",
        flush=True
    )

os.makedirs(output_path, exist_ok=True)

vectorstore.save_local(str(output_path))

print("Role-based FAISS database created successfully!", flush=True)
print("Saved at:", output_path)
