from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import fitz  # PyMuPDF


class VectorStore:
    def __init__(self):
        # 🔥 load embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.documents = []
        self.embeddings = None
        self.index = None

    # =========================
    # 📄 LOAD PDF
    # =========================
    def load_pdf(self, path):
        doc = fitz.open(path)
        text = ""

        for page in doc:
            text += page.get_text()

        return text

    # =========================
    # 🧠 BUILD INDEX (EMBEDDINGS)
    # =========================
    def build_index(self, documents):
        self.documents = documents

        # convert text → vectors
        embeddings = self.model.encode(documents)

        self.embeddings = np.array(embeddings).astype("float32")

        # create FAISS index
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)

        self.index.add(self.embeddings)

    # =========================
    # 🔍 QUERY (SEMANTIC SEARCH)
    # =========================
    def query(self, query, k=3):
        query_embedding = self.model.encode([query]).astype("float32")

        distances, indices = self.index.search(query_embedding, k)

        results = [self.documents[i] for i in indices[0]]

        return results