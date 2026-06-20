import os

from anthropic import Anthropic
from anthropic.types import MessageParam, TextBlock
from dotenv import load_dotenv

from backend.vector_store import search_chunks

load_dotenv()

client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

MODEL = "claude-sonnet-4-6"


def extract_text(response) -> str:
    block = response.content[0]

    if isinstance(block, TextBlock):
        return block.text

    return str(block)


def build_context(results: dict) -> tuple[str, list[str]]:
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    context_parts = []
    sources = []

    for index, document in enumerate(documents, start=1):
        metadata = metadatas[index - 1]

        source = f'{metadata["file_name"]} - Chunk {metadata["chunk_number"]}'
        sources.append(source)

        context_parts.append(
            f"""
Source: {source}

Content:
{document}
"""
        )

    context = "\n\n".join(context_parts)

    return context, sources


def ask_knowledge_base(question: str) -> dict:
    results = search_chunks(
        question=question,
        top_k=5
    )

    context, sources = build_context(results)

    prompt = f"""
You are an enterprise knowledge assistant.

Answer the question using ONLY the provided context.

Rules:
- Do not use outside knowledge.
- If the answer is not present in the context, say:
  "I could not find this information in the provided documents."
- Mention the relevant source document names.
- Keep the answer clear and professional.

Context:
{context}

Question:
{question}
"""

    messages: list[MessageParam] = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        messages=messages
    )

    answer = extract_text(response)

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":
    user_question = "What does the security policy say about access control?"

    result = ask_knowledge_base(user_question)

    print("QUESTION")
    print("=" * 80)
    print(result["question"])

    print("\nANSWER")
    print("=" * 80)
    print(result["answer"])

    print("\nSOURCES")
    print("=" * 80)

    for source in result["sources"]:
        print("-", source)