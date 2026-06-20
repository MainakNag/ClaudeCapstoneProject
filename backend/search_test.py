from vector_store import search_chunks


question = "What does the security policy say about access control?"

results = search_chunks(
    question=question,
    top_k=3
)

print("QUESTION")
print("=" * 80)
print(question)

print("\nSEARCH RESULTS")
print("=" * 80)

documents = results["documents"][0]
metadatas = results["metadatas"][0]

for index, document in enumerate(documents, start=1):
    metadata = metadatas[index - 1]

    print(f"\nResult {index}")
    print("-" * 80)
    print("Source:", metadata["file_name"])
    print("Chunk:", metadata["chunk_number"])
    print("Preview:")
    print(document[:1000])