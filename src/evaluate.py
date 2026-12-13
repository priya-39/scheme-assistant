
from sentence_transformers import SentenceTransformer
from retrieve import load_chunks, build_index, search


questions = [
    # English questions
    "How much financial assistance does PM-KISAN provide to farmers every year?",
    "What is the maximum age for opening a Sukanya Samriddhi account?",
    "What are the benefits provided under PM-JAY?",
    "What is the objective of Pradhan Mantri Jan Dhan Yojana?",
    "What is the objective of PMAY Urban 2.0?",

    # Hindi questions
    "पीएम किसान योजना के तहत किसानों को हर साल कितनी राशि मिलती है?",
    "सुकन्या समृद्धि योजना में खाता खोलने की अधिकतम आयु क्या है?",
    "PM-JAY के तहत कितने रुपये तक का स्वास्थ्य कवर मिलता है?",
    "प्रधानमंत्री जन धन योजना का मुख्य उद्देश्य क्या है?",
    "प्रधानमंत्री आवास योजना शहरी 2.0 के लिए कौन पात्र है?",

    # Unrelated questions
    "Who is the Prime Minister of Japan?",
    "What is the capital of France?"
]


print("Loading PDF chunks...")
chunks = load_chunks()
print("Total chunks:", len(chunks))

print("\nLoading embedding model...")
model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

print("\nBuilding FAISS index...")
index = build_index(chunks, model)

for i, question in enumerate(questions, start=1):
    print("\n" + "=" * 60)
    print(f"QUESTION {i}: {question}")
    print("=" * 60)

    context, best_score = search(
        question,
        model,
        index,
        chunks,
        top_k=3
    )

    print(f"Best similarity score: {best_score:.4f}")
    print("\nTop 3 retrieved sources:")

    for source in context.split("\n\n"):
        if source.strip():
            print(source.split("Content:")[0].strip())
