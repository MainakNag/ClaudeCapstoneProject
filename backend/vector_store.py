from pathlib import Path

import chromadb


PROJECT_ROOT = Path(__file__).parent.parent
VECTOR_DB_PATH = PROJECT_ROOT / "vector_db"
COLLECTION_NAME = "knowledge_base"


def get_collection():
    client = chromadb.PersistentClient(
        path=str(VECTOR_DB_PATH)
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    return collection


def store_chunks(chunks: list[dict]) -> int:
    collection = get_collection()

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:
        chunk_id = f'{chunk["file_name"]}_{chunk["chunk_number"]}'

        ids.append(chunk_id)
        documents.append(chunk["content"])
        metadatas.append(
            {
                "file_name": chunk["file_name"],
                "chunk_number": chunk["chunk_number"]
            }
        )

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    return len(chunks)


def search_chunks(question: str, top_k: int = 5) -> dict:
    collection = get_collection()

    results = collection.query(
        query_texts=[question],
        n_results=top_k
    )

    return results