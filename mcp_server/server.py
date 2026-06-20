
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from mcp.server.fastmcp import FastMCP

from backend.vector_store import search_chunks

from backend.document_loader import read_pdf

from agents.orchestrator import run_security_analysis_agent


mcp = FastMCP(
    "Enterprise Knowledge Assistant"
)


@mcp.tool()
def list_documents() -> list[str]:
    """
    Return all documents available in KnowledgeBase.
    """

    knowledge_base = Path("KnowledgeBase")

    documents = []

    for file in knowledge_base.iterdir():

        if file.is_file():

            documents.append(file.name)

    return documents


@mcp.tool()
def search_documents(
    query: str
) -> list[dict]:
    """
    Search documents using ChromaDB.
    """

    results = search_chunks(
        question=query,
        top_k=3
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    output = []

    for index, document in enumerate(documents):

        metadata = metadatas[index]

        output.append(
            {
                "source": metadata["file_name"],
                "chunk": metadata["chunk_number"],
                "content": document[:1000]
            }
        )

    return output


@mcp.tool()
def generate_security_summary() -> dict:
    """
    Generate a security-focused summary using the knowledge base.
    """

    results = search_chunks(
        question="access control privileged access authentication information security policy ISO 27001",
        top_k=5
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    findings = []

    for index, document in enumerate(documents):
        metadata = metadatas[index]

        findings.append(
            {
                "source": metadata["file_name"],
                "chunk": metadata["chunk_number"],
                "content": document[:1200]
            }
        )

    return {
        "summary_topic": "Security Assessment Context",
        "retrieved_findings": findings
    }

@mcp.tool()
def summarize_document(document_name: str) -> dict:
    """
    Summarize a selected document from the KnowledgeBase.
    """

    file_path = PROJECT_ROOT / "KnowledgeBase" / document_name

    if not file_path.exists():
        return {
            "error": f"Document not found: {document_name}"
        }

    text = read_pdf(file_path)

    return {
        "document": document_name,
        "summary_context": text[:5000]
    }


@mcp.tool()
def compare_documents(
    first_document: str,
    second_document: str
) -> dict:
    """
    Compare two documents from the KnowledgeBase.
    """

    first_path = PROJECT_ROOT / "KnowledgeBase" / first_document
    second_path = PROJECT_ROOT / "KnowledgeBase" / second_document

    if not first_path.exists():
        return {
            "error": f"Document not found: {first_document}"
        }

    if not second_path.exists():
        return {''
            "error": f"Document not found: {second_document}"
        }

    first_text = read_pdf(first_path)
    second_text = read_pdf(second_path)

    return {
        "first_document": first_document,
        "second_document": second_document,
        "first_document_context": first_text[:4000],
        "second_document_context": second_text[:4000]
    }

@mcp.tool()
def run_security_analysis(query: str) -> dict:
    """
    Run a multi-agent security analysis workflow.

    Agents involved:
    1. Research Agent
    2. Analyst Agent
    3. Reviewer Agent
    4. Report Writer Agent
    """

    result = run_security_analysis_agent(query)

    return {
        "query": result["query"],
        "final_report": result["final_report"]
    }

if __name__ == "__main__":
    mcp.run()