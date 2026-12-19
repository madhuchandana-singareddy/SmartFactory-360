from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

print("Loading embedding model...", flush=True)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Loading FAISS vector database...", flush=True)

vectorstore = FAISS.load_local(
    "data/vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

print("RAG Retriever created successfully!", flush=True)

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