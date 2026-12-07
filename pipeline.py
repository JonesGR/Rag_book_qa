from pdf_loader import load_pdf
from chunking import chunk_text
from embeddings import embed
from vector_db import add_chunk
from retriever import retrieve
from llm_client import ask_llm

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("rag.log", encoding="utf-8")
    ],
    force=True
)

def build_index(pdf_path: str):
    logging.info("START INDEXING: %s", pdf_path)

    text = load_pdf(pdf_path)
    logging.info("PDF loaded, text length: %d", len(text))

    chunks = chunk_text(text)
    logging.info("Chunks created: %d", len(chunks))

    for i, chunk in enumerate(chunks):
        emb = embed(chunk)
        add_chunk(str(i), chunk, emb)

    logging.info("INDEXING FINISHED: %d chunks", len(chunks))

    print(f"Zindeksowano {len(chunks)} chunków")


def query_system(question: str):
    logging.info("QUESTION: %s", question)

    docs = retrieve(question, k=8)

    logging.info("RETRIEVED DOCS COUNT: %d", len(docs))


    context = "\n\n".join(docs)

    logging.info("CONTEXT LENGTH: %d", len(context))
    logging.info("=== CONTEXT ===")
    logging.info(context)

    answer = ask_llm(context, question)

    logging.info("ANSWER: %s", answer)

    return answer