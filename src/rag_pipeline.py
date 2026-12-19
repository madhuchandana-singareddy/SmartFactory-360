
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load embedding model
print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load existing FAISS database
print("Loading FAISS vector database...")

vectorstore = FAISS.load_local(
    "data/vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

# Create retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

print("RAG Retriever created successfully!")

# Test retrieval
while True:
    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        break

    results = retriever.invoke(question)

    print("\nRetrieved Documents:")

    for i, doc in enumerate(results, 1):
        print(f"\nDocument {i}:")
        print(doc.page_content)
        print("-" * 50)
