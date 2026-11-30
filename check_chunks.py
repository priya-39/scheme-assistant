import json

with open("data/processed/chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

for c in chunks:
    if c["filename"] == "SukanyaSamriddhiAccountSchemeRule.pdf":
        if "not attained the age of ten years" in c["text"].lower():
            print("FOUND EXACT ANSWER!")
            print("Page:", c["page"])
            print("Full passage:")
            print(c["text"])
            print("=" * 70)