from fastapi import APIRouter

from src.infrastructure.chromadb.store import ChromaDbStore
from src.infrastructure.ollama.embedding import OllamaEmbedding
from src.infrastructure.ollama.llm import OllamaLLM

router = APIRouter()
embedding_service = OllamaEmbedding()
store = ChromaDbStore()
llm = OllamaLLM()


@router.post("/ask")
async def ask(question: str):
    query_embedding = embedding_service.get_embedding(question)
    results = store.search(query_embedding, k=5)
    context = "\n\n".join(results["documents"][0])
    sources = []
    prompt = f"""
       You are an AI code assistant.
       
       Answer ONLY from the provided code context.
       
       Rules:
       - Never use external knowledge.
       - If something is not visible in the context, say "این اطلاعات در کد موجود نیست."
       - Mention the function names and file paths when possible.
       - Do not guess.

       {context}

       Question:
       {question}
       """

    answer = llm.generate(prompt)
    for meta in results["metadatas"][0]:
        sources.append({
        "file": meta["file_path"],
        "start": meta["start"],
        "end": meta["end"]
    })
    return {
        "answer": answer,
        "sources": sources,
    }
