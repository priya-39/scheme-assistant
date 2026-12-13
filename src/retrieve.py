
import json
import faiss
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

CHUNKS_FILE = PROCESSED_DIR / "chunks.json"
INDEX_FILE = PROCESSED_DIR / "faiss.index"

# Multilingual model: supports English and Hindi
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

def load_chunks():

    # If chunks.json does not exist, generate it from PDFs
    if not CHUNKS_FILE.exists():
        print("Chunks file not found. Running PDF ingestion...")

        from ingest import main as run_ingestion
        run_ingestion()

    # Load generated chunks
    with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        raise ValueError("No chunks were generated. Please check the PDF files.")

    print("Total chunks loaded:", len(chunks))

    return chunks

def build_index(chunks, model):
    texts = [chunk["text"] for chunk in chunks]

    print("\nGenerating embeddings...")
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    # FAISS requires float32 vectors
    embeddings = np.asarray(embeddings, dtype="float32")

    # Normalize vectors for cosine similarity
    faiss.normalize_L2(embeddings)

    # Inner product on normalized vectors = cosine similarity
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, str(INDEX_FILE))

    print("\nFAISS index created successfully!")
    print("Total indexed chunks:", index.ntotal)
    print("Saved at:", INDEX_FILE)

    return index



def search(query, model, index, chunks, top_k=5):
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(query_embedding, dtype="float32")
    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(query_embedding, top_k)

    retrieved_context = []

    print("\n" + "=" * 60)
    print("QUESTION:", query)
    print("=" * 60)

    for rank, (score, idx) in enumerate(
        zip(scores[0], indices[0]), start=1
    ):
        if idx == -1:
            continue

        result = chunks[idx]

        print(f"\n--- Result {rank} ---")
        print(f"Similarity score: {score:.4f}")
        print(f"PDF: {result['filename']}")
        print(f"Scheme: {result['scheme']}")
        print(f"Page: {result['page']}")
        print("Text:")
        print(result["text"][:700])
        print("-" * 60)

        # IMPORTANT: This must be inside the for loop
        retrieved_context.append(
            f"""Source: {result['filename']}
Scheme: {result['scheme']}
Page: {result['page']}
Content: {result['text']}"""
        )

    return "\n\n".join(retrieved_context), float(scores[0][0])


def main():
    print("Loading text chunks...")
    chunks = load_chunks()
    print("Total chunks:", len(chunks))

    print("\nLoading multilingual model...")
    model = SentenceTransformer(MODEL_NAME)

    # Build the index
    index = build_index(chunks, model)

    print("\nSearch system ready!")
    print("Type 'exit' to stop.")

    while True:
        query = input("\nEnter your question: ").strip()

        if query.lower() == "exit":
            print("Search session ended.")
            break

        if not query:
            continue

        search(query, model, index, chunks)

if __name__ == "__main__":
    main()
