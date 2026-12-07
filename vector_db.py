import chromadb


client = chromadb.PersistentClient(path="./chroma_db")
client.delete_collection("book")
collection = client.create_collection("book")


def add_chunk(chunk_id: str, text: str, embedding: list):
    collection.add(
        ids=[chunk_id],
        documents=[text],
        embeddings=[embedding]
    )

def search(query_embedding: list, k: int):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    return results["documents"][0]