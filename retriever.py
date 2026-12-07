from embeddings import embed
from vector_db import search

def retrieve(query: str, k: int):
    query_emb = embed(query)
    return search(query_emb, k=k)
