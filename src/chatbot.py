
import os
import pandas as pd

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


# --------------------------------------------------
# 1. LOAD ENVIRONMENT AND DATASET
# --------------------------------------------------

load_dotenv()

DATA_PATH = "data/manufacture cleaned set.csv"
VECTORSTORE_PATH = "data/vectorstore"

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY is missing in your .env file.")

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Total records:", len(df))


# --------------------------------------------------
# 2. LOAD EMBEDDINGS AND FAISS VECTOR DATABASE
# --------------------------------------------------

print("\nLoading vector database...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    VECTORSTORE_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

print("Vector database loaded successfully!")


# --------------------------------------------------
# 3. INITIALIZE GEMINI
# --------------------------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.3
)


# --------------------------------------------------
# 4. RESPONSE TEXT EXTRACTION
# --------------------------------------------------

def extract_text(response):

    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):

        parts = []

        for item in content:

            if isinstance(item, str):
                parts.append(item)

            elif isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text", ""))

        return " ".join(parts).strip()

    return str(content).strip()


# --------------------------------------------------
# 5. QUERY REWRITING
# --------------------------------------------------

rewrite_prompt = ChatPromptTemplate.from_template(
    """
    Rewrite the user's question into a short, clear search query
    for a supply chain and inventory knowledge database.

    Do not generate SQL or Python code.
    Return only the rewritten search query.

    User question: {question}
    """
)

rewrite_chain = rewrite_prompt | llm


# --------------------------------------------------
# 6. MMR RETRIEVER
# --------------------------------------------------

retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)


# --------------------------------------------------
# 7. BM25 KEYWORD RETRIEVER
# --------------------------------------------------

documents = list(vectorstore.docstore._dict.values())

bm25_retriever = BM25Retriever.from_documents(
    documents,
    k=5
)


# --------------------------------------------------
# 8. ANSWER GENERATION PROMPT
# --------------------------------------------------

answer_prompt = ChatPromptTemplate.from_template(
    """
    You are an AI Supply Chain and Inventory Assistant.

    Answer the user's question using only the information
    provided in the context.

    Rules:
    1. Do not invent product details or numbers.
    2. If the answer is not available in the context,
       clearly say that the information could not be found.
    3. For stock status, a product is low stock when
       current_stock is less than or equal to reorder_level.
    4. Explain the answer in simple English.

    Context:
    {context}

    User question:
    {question}

    Answer:
    """
)

answer_chain = answer_prompt | llm


# --------------------------------------------------
# 9. CHATBOT
# --------------------------------------------------

print("\n======================================")
print(" SUPPLY CHAIN RAG CHATBOT")
print("======================================")
print("Ask questions about your inventory.")
print("Type 'exit' to stop the chatbot.")


while True:

    question = input("\nYou: ").strip()

    # Empty question validation
    if not question:
        print("Please enter a valid question.")
        continue

    if question.lower() in ["exit", "quit", "bye"]:
        print("Chatbot: Thank you! Goodbye.")
        break

    user_question = question.lower()

    # --------------------------------------------------
    # 10. EXACT INVENTORY ANALYTICS
    # --------------------------------------------------

    if (
        "average supplier rating" in user_question
        or "average rating" in user_question
    ):

        average_rating = df["supplier_rating"].mean()

        print("\nAI Answer:")
        print(f"Average supplier rating: {average_rating:.2f}")
        continue

    elif (
        "low stock" in user_question
        and any(word in user_question for word in
                ["total", "count", "how many", "number", "quantity"])
    ):

        low_stock_count = (
            df["current_stock"] <= df["reorder_level"]
        ).sum()

        print("\nAI Answer:")
        print(f"Total low stock products: {low_stock_count}")
        continue

    elif (
        "normal stock" in user_question
        and any(word in user_question for word in
                ["total", "count", "how many", "number", "quantity"])
    ):

        normal_stock_count = (
            df["current_stock"] > df["reorder_level"]
        ).sum()

        print("\nAI Answer:")
        print(f"Total normal stock products: {normal_stock_count}")
        continue

    elif (
        "total products" in user_question
        or "total records" in user_question
        or "how many products" in user_question
        or "number of products" in user_question
    ):

        print("\nAI Answer:")
        print(f"Total products: {len(df)}")
        continue

    # --------------------------------------------------
    # 11. QUERY REWRITING
    # --------------------------------------------------

    print("\nRewriting query...")

    try:

        rewritten_response = rewrite_chain.invoke(
            {"question": question}
        )

        search_query = extract_text(rewritten_response)

        if not search_query:
            search_query = question

        print("Rewritten Query:", search_query)

    except Exception as e:

        print("Query rewriting failed:", e)
        search_query = question

    # --------------------------------------------------
    # 12. HYBRID SEARCH
    # --------------------------------------------------

    print("\nPerforming Hybrid Search...")

    try:

        mmr_results = retriever.invoke(search_query)

        bm25_results = bm25_retriever.invoke(search_query)

        print("MMR Results:", len(mmr_results))
        print("BM25 Results:", len(bm25_results))

        combined_results = []
        seen_documents = set()

        for doc in mmr_results + bm25_results:

            if doc.page_content not in seen_documents:

                combined_results.append(doc)
                seen_documents.add(doc.page_content)

        results = combined_results[:5]

        print("Hybrid Results:", len(results))

    except Exception as e:

        print("Search failed:", e)
        continue

    # --------------------------------------------------
    # 13. CHECK SEARCH RESULTS
    # --------------------------------------------------

    if not results:

        print("\nAI Answer:")
        print("Sorry, no relevant documents were found.")
        continue

    # --------------------------------------------------
    # 14. GENERATE ANSWER
    # --------------------------------------------------

    context = "\n\n".join(
        doc.page_content for doc in results
    )

    print("\nGenerating answer...")

    try:

        response = answer_chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        answer = extract_text(response)

        print("\nAI Answer:")
        print(answer)

    except Exception as e:

        print("Answer generation failed:", e)
        continue

    # --------------------------------------------------
    # 15. DISPLAY SOURCE DOCUMENTS
    # --------------------------------------------------

    print("\nSource Documents:")

    for index, doc in enumerate(results, start=1):

        print(f"\nSource {index}:")
        print(doc.page_content[:300])

    print("\n--------------------------------------")
