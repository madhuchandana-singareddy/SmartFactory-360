
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os

# Read prepared documents
file_path = "data/processed/documents.txt"

documents = []

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

chunks = content.split("\n\n---\n\n")

for chunk in chunks:
    if chunk.strip():
        documents.append(Document(page_content=chunk))

print("Documents loaded:", len(documents))

# Initialize embedding model
print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Process documents in batches
batch_size = 64
vectorstore = None

print("Creating FAISS vector database...")

for i in range(0, len(documents), batch_size):
    batch = documents[i:i + batch_size]

    if vectorstore is None:
        vectorstore = FAISS.from_documents(batch, embeddings)
    else:
        vectorstore.add_documents(batch)

    print(
        f"Processed {min(i + batch_size, len(documents))}"
        f" / {len(documents)} documents"
    )

# Save vector database
os.makedirs("data/vectorstore", exist_ok=True)

vectorstore.save_local("data/vectorstore")

print("FAISS vector database created successfully!")
