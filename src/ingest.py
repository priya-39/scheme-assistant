import pymupdf as fitz
import csv
import json
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
PDF_DIR = BASE_DIR / "data" / "pdfs"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
SOURCES_FILE = BASE_DIR / "data" / "sources.csv"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Chunk settings
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100


def load_sources():
    with open(SOURCES_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return {row["filename"]: row for row in reader}


def create_chunks(text):
    text = " ".join(text.split())
    chunks = []

    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def main():
    sources = load_sources()
    all_chunks = []
    chunk_id = 0

    pdf_files = list(PDF_DIR.glob("*.pdf"))

    print(f"Found {len(pdf_files)} PDF files.")

    for pdf_path in pdf_files:

        filename = pdf_path.name

        if filename not in sources:
            print(f"WARNING: {filename} not in sources.csv")
            continue

        metadata = sources[filename]

        print(f"Processing: {filename}")

        try:
            doc = fitz.open(pdf_path)

            for page_number, page in enumerate(doc, start=1):
                text = page.get_text()

                page_chunks = create_chunks(text)

                for chunk in page_chunks:
                    all_chunks.append({
                        "id": chunk_id,
                        "text": chunk,
                        "filename": filename,
                        "scheme": metadata["scheme"],
                        "category": metadata["category"],
                        "year": metadata["year"],
                        "page": page_number
                    })

                    chunk_id += 1

            doc.close()

        except Exception as error:
            print(f"ERROR processing {filename}: {error}")

    output_file = PROCESSED_DIR / "chunks.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, indent=4, ensure_ascii=False)

    print("\nIngestion completed!")
    print(f"Total PDFs: {len(pdf_files)}")
    print(f"Total chunks: {len(all_chunks)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()
