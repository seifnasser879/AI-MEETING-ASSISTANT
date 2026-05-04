from langchain_community.vectorstores import FAISS
from config import chatmodel, embedding_model, index_path


def load_vector_store():
    try:
        return FAISS.load_local(
            index_path,
            embedding_model,
            allow_dangerous_deserialization=True
        )
    except Exception:
        return None


def chatbot_answer(query: str):

    vector_store = load_vector_store()

    if vector_store is None:
        return "⚠️ No meeting data available. Run pipeline first."

    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 5, "fetch_k": 20}
    )

    docs = retriever.get_relevant_documents(query)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a meeting assistant.

Context:
{context}

Question:
{query}

Answer clearly and only from context.
"""

    response = chatmodel.invoke(prompt)

    return response.content if hasattr(response, "content") else str(response)