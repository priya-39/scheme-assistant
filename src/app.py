from sentence_transformers import SentenceTransformer
from retrieve import load_chunks, build_index, search
from generate import generate_answer

SIMILARITY_THRESHOLD = 0.45

print("Loading PDF chunks...")
chunks = load_chunks()
print("Total chunks:", len(chunks))

print("\nLoading multilingual model...")
embedding_model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

print("\nBuilding FAISS index...")
index = build_index(chunks, embedding_model)

print("\nGovernment Scheme Assistant is ready!")
print("Type 'exit' to stop.")

while True:
    question = input("\nAsk your question: ").strip()

    if question.lower() == "exit":
        print("Assistant stopped.")
        break

    if not question:
        continue

    context, best_score = search(
        question,
        embedding_model,
        index,
        chunks,
        top_k=5
    )

    print(f"\nBest similarity score: {best_score:.4f}")

    if not context.strip() or best_score < SIMILARITY_THRESHOLD:
        print("\nAssistant Answer:")
        print("I could not find this information in the available documents.")
        continue

    print("\nGenerating answer...")

    try:
        answer = generate_answer(question, context)

        print("\nAssistant Answer:")
        print(answer)

    except Exception as e:
        print("\nGemini API Error:")
        print("Could not generate an answer. Please try again later.")
        print("Error:", str(e)[:300])

    print("\nSources:")

    for source in context.split("\n\n"):
        if source.strip():
            print(source.split("Content:")[0].strip())
