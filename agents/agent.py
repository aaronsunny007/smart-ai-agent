import re
from rag.retriever import VectorStore
from models.llm import get_llm_response
from agents.tools import calculator_tool, web_search_tool

# =========================
# 📦 LOAD VECTOR STORE (PDF)
# =========================
vs = VectorStore()

pdf_text = vs.load_pdf("data/aaron_profile.pdf")
lines = [line.strip() for line in pdf_text.split("\n") if line.strip()]
documents = [" ".join(lines[i:i+5]) for i in range(0, len(lines), 5)]
vs.build_index(documents)


def run_agent(query: str, session):
    query = query.lower().strip()

    # =========================
    # 🧠 SESSION INIT
    # =========================
    if "memory" not in session:
        session["memory"] = []

    if "last_entity" not in session:
        session["last_entity"] = None

    # =========================
    # 🧠 ENTITY DETECTION
    # =========================
    def detect_entity(q):
        if "ronaldo" in q:
            return "ronaldo"
        if "denny" in q or "aaron" in q:
            return "denny"
        return None

    detected = detect_entity(query)
    if detected:
        session["last_entity"] = detected

    # =========================
    # 🔁 PRONOUN FIX
    # =========================
    if session["last_entity"]:
        entity = session["last_entity"]

        query = query.replace(" he ", f" {entity} ")
        query = query.replace(" his ", f" {entity} ")
        query = query.replace(" him ", f" {entity} ")

        if query.startswith("he "):
            query = query.replace("he ", f"{entity} ", 1)

    # =========================
    # 🧮 CALCULATOR
    # =========================
    if re.search(r"[\d\.\+\-\*/%]+", query):
        try:
            result = calculator_tool(query)
        except:
            result = "Error"

        session["memory"].append({"q": query, "a": result})
        return f"🧮 {result}"

    # =========================
    # 📚 RAG (DENNY ONLY)
    # =========================
    if session["last_entity"] == "denny":
        rag_query = query

        if "interest" in rag_query or "intrest" in rag_query:
            rag_query = "interests hobbies likes"

        docs = vs.query(rag_query, k=3)
        context = "\n".join(docs)

        if context.strip():
            prompt = f"""
Answer ONLY using this context.
Be accurate and short.
Do NOT guess. If not found say: Not found.

Context:
{context}

Question:
{query}
"""
            answer = get_llm_response(prompt).strip()
        else:
            answer = "Not found in profile data."

        session["memory"].append({"q": query, "a": answer})
        return f"📚 {answer}"

    # =========================
    # 🌐 WEB SEARCH
    # =========================
    web = web_search_tool(query)

    if web and len(web) > 40:
        session["memory"].append({"q": query, "a": web})
        return f"🌐 {web}"

    # =========================
    # 🤖 LLM FALLBACK
    # =========================
    llm = get_llm_response(query)
    session["memory"].append({"q": query, "a": llm})

    return f"🤖 {llm}"