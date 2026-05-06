from rag.retriever import VectorStore

documents = [
    "Machine learning is amazing",
    "Cybersecurity protects systems",
    "Artificial intelligence is powerful",
    "Football is a sport"
]

vs = VectorStore()
vs.build_index(documents)

query = "What is AI?"

results = vs.query(query)

print("Query:", query)
print("Results:")
for r in results:
    print("-", r)