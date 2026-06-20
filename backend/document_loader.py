from pathlib import Path

from pypdf import PdfReader

from backend.chunker import chunk_text

from backend.vector_store import store_chunks

PROJECT_ROOT = Path(__file__).parent.parent

KNOWLEDGE_BASE_PATH = PROJECT_ROOT / "KnowledgeBase"

ALLOWED_PDFS = [
    "Information-Security-Policy.pdf",
    "ISO_IEC-270012022-ed.3.pdf"
]


def read_pdf(file_path: Path) -> str:
    text = ""

    reader = PdfReader(str(file_path))

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text()

        if page_text:
            text += f"\n\n--- Page {page_number} ---\n"
            text += page_text

    return text


def load_pdf_documents() -> list[dict]:
    documents = []

    for file_name in ALLOWED_PDFS:
        file_path = KNOWLEDGE_BASE_PATH / file_name

        if not file_path.exists():
            print(f"Missing file: {file_name}")
            continue

        print(f"Reading: {file_name}")

        text = read_pdf(file_path)

        documents.append(
            {
                "file_name": file_name,
                "file_path": str(file_path),
                "text": text,
                "word_count": len(text.split()),
                "character_count": len(text)
            }
        )

    return documents


if __name__ == "__main__":
    loaded_documents = load_pdf_documents()

    print("\nPDF LOAD REPORT")
    print("=" * 80)

    for document in loaded_documents:
        print("\nFile:", document["file_name"])
        print("Words:", document["word_count"])
        print("Characters:", document["character_count"])
        print("Preview:")
        print(document["text"][:1000])
        print("-" * 80)

    all_chunks = []

    for document in loaded_documents:
        chunks = chunk_text(
            text=document["text"],
            chunk_size=300,
            overlap=50
        )

        for index, chunk in enumerate(chunks, start=1):
            all_chunks.append(
                {
                    "file_name": document["file_name"],
                    "chunk_number": index,
                    "content": chunk
                }
            )

    print("\nCHUNK REPORT")
    print("=" * 80)
    print("Total Chunks:", len(all_chunks))

    print("\nFIRST CHUNK")
    print("-" * 80)
    print(all_chunks[0]["content"][:1000])

    stored_count = store_chunks(all_chunks)

    print("\nVECTOR DB REPORT")
    print("=" * 80)
    print("Chunks Stored:", stored_count)