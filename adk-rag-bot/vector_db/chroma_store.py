import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="knowledge_base"
)

def store_chunks(chunks, embeddings):

    for i in range(len(chunks)):

        collection.add(
            ids=[str(i)],
            documents=[chunks[i]],
            embeddings=[embeddings[i]]
        )

def search(query_embedding):

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=10
    )

    return results["documents"][0]