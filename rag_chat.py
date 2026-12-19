
import os
import re
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Loading FAISS database...")

vectorstore = FAISS.load_local(
    "data/vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)

prompt = ChatPromptTemplate.from_template("""
You are a helpful Supply Chain AI Assistant.
Answer using only the context below.
If information is missing, say:
"I could not find this information in the available supply-chain documents."

Context:
{context}

Question:
{question}

Answer:
""")

chain = prompt | llm

print("Supply Chain RAG Chatbot Ready!")

while True:
    question = input("\nAsk your question (type exit to stop): ")

    if question.lower().strip() == "exit":
        print("Goodbye!")
        break

    print("Searching documents...")

    docs = retriever.invoke(question)

    product_ids = re.findall(r"PRD\d+", question.upper())

    if product_ids:
        for doc in vectorstore.docstore._dict.values():
            if any(pid in doc.page_content for pid in product_ids):
                docs = [doc]
                break

    print("Retrieved documents:", len(docs))

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    print("Sending question to Groq...")

    try:
        response = chain.invoke({
            "context": context,
            "question": question
        })

        print("\nAI Answer:")
        print(response.content)

    except Exception as e:
        print("Error:", str(e))
