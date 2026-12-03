
import os
from langchain_openai import ChatOpenAI


def retrieve(query: str, vectorstore, k: int = 2) -> list[str]:
    results = vectorstore.similarity_search(query, k=k)

    return [
        f"Content:\n{doc.page_content}\n\n"
        f"Metadata:\n{doc.metadata}"
        for doc in results
    ]


def generate(query: str, retrieved_chunks: list[str], model) -> str:
    context = "\n\n---\n\n".join(retrieved_chunks)

    prompt = f"""
You are an AI assistant answering questions about AuroraStay Hotels policies.

User Query:
{query}

Retrieved Policy Information:
{context}

Rules:
1. Use only information supported by the retrieved policy information.
2. Do not use outside knowledge or assumptions.
3. Include relevant conditions, exclusions, limits, and exceptions.
4. Answer the user's question directly and concisely.
5. Do not invent hotel policies.
6. If the information is insufficient, say:
"The available policy documents do not contain enough information to answer this question."

Answer:
"""

    response = model.invoke(prompt)
    return response.content


def rag(
    query: str,
    vectorstore,
    k: int = 6,
    model_name: str = "gpt-4o-mini",
    temperature: float = 0.0,
    top_p: float = 1.0,
    max_tokens: int = 512,
):
    model = ChatOpenAI(
        model=model_name,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_BASE_URL") or None,
    )

    retrieved_chunks = retrieve(
        query=query,
        vectorstore=vectorstore,
        k=k,
    )

    answer = generate(
        query=query,
        retrieved_chunks=retrieved_chunks,
        model=model,
    )

    return answer, retrieved_chunks
