import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from retrieve import load_chunks, build_index


# Evaluation settings
TOP_K = 3
SIMILARITY_THRESHOLD = 0.45

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "eval" / "eval_dataset.json"


def retrieve_top_k(question, model, index, chunks):
    """Retrieve the top K chunks for a question."""

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(query_embedding, TOP_K)

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx != -1:
            chunk = chunks[idx]

            results.append({
                "scheme": chunk["scheme"],
                "page": chunk["page"],
                "filename": chunk["filename"],
                "score": float(score)
            })

    return results


# Load evaluation dataset
print("Loading evaluation dataset...")

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

print("Total questions:", len(dataset))


# Load PDF chunks
print("\nLoading PDF chunks...")
chunks = load_chunks()
print("Total chunks:", len(chunks))


# Load embedding model
print("\nLoading embedding model...")

model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)


# Build FAISS index
print("\nBuilding FAISS index...")
index = build_index(chunks, model)


# Metric storage
precision_scores = []
recall_scores = []
mrr_scores = []

unrelated_total = 0
unrelated_rejected = 0


# Evaluate each question
for item in dataset:

    question_id = item["id"]
    question = item["question"]
    expected_scheme = item["expected_scheme"]

    results = retrieve_top_k(
        question,
        model,
        index,
        chunks
    )

    best_score = results[0]["score"] if results else 0.0

    print("\n" + "=" * 65)
    print(f"QUESTION {question_id}: {question}")
    print("=" * 65)

    print(f"Expected scheme: {expected_scheme}")
    print(f"Best similarity score: {best_score:.4f}")

    print("\nRetrieved results:")

    for rank, result in enumerate(results, start=1):
        print(
            f"Rank {rank}: {result['scheme']} | "
            f"Page {result['page']} | "
            f"Score: {result['score']:.4f}"
        )

    # Relevant questions
    if expected_scheme is not None:

        relevant_ranks = [
            rank
            for rank, result in enumerate(results, start=1)
            if result["scheme"] == expected_scheme
        ]

        # Precision@3
        precision = len(relevant_ranks) / TOP_K

        # Scheme-level Recall@3 (hit rate)
        recall = 1 if relevant_ranks else 0

        # Mean Reciprocal Rank contribution
        mrr = 1 / relevant_ranks[0] if relevant_ranks else 0

        precision_scores.append(precision)
        recall_scores.append(recall)
        mrr_scores.append(mrr)

        print("\nExpected scheme found:", bool(relevant_ranks))

    # Unrelated questions
    else:

        unrelated_total += 1

        rejected = best_score < SIMILARITY_THRESHOLD

        if rejected:
            unrelated_rejected += 1

        print("\nUnrelated query rejected:", rejected)


# Final evaluation results
print("\n\n" + "=" * 65)
print("FINAL RETRIEVAL EVALUATION RESULTS")
print("=" * 65)

if precision_scores:

    print(f"Precision@{TOP_K}: "
          f"{np.mean(precision_scores):.4f}")

    print(f"Recall@{TOP_K} (Scheme Hit Rate): "
          f"{np.mean(recall_scores):.4f}")

    print(f"MRR@{TOP_K}: "
          f"{np.mean(mrr_scores):.4f}")

if unrelated_total:

    rejection_rate = unrelated_rejected / unrelated_total

    print(
        f"Unrelated Query Rejection Rate: "
        f"{unrelated_rejected}/{unrelated_total} "
        f"({rejection_rate:.2%})"
    )

print("\nEvaluation completed.")
