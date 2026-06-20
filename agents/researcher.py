from backend.vector_store import search_chunks
from agents.execution_log import log_step

import time
from reliability.tracing import start_trace, end_trace

def research_agent(state):
    start = time.time()

    start_trace(state, "Research Agent")

    query = state["query"]

    results = search_chunks(
        question=query,
        top_k=5
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    evidence = []

    for index, document in enumerate(documents):

        metadata = metadatas[index]

        evidence.append(
            {
                "source": metadata["file_name"],
                "chunk": metadata["chunk_number"],
                "content": document[:1200]
            }
        )

    state["retrieved_chunks"] = evidence

    log_step(
        state,
        "Research Agent",
        f"Retrieved {len(evidence)} evidence chunks"
    )

    elapsed = time.time() - start

    end_trace(
        state,
        "Research Agent",
        elapsed
    )

    return state