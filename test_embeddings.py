from rag.embeddings import get_embeddings

texts = [
    "Machine learning is amazing",
    "AI is powerful"
]

embeddings = get_embeddings(texts)

print(len(embeddings), len(embeddings[0]))