import ollama

def embedQuery(query: str):
    response = ollama.embed(
        model="nomic-embed-text",
        input=query
    )
    return response.embeddings[0]
    

def embedDocuments(documents: list[str]):
    response = ollama.embed(
        model="nomic-embed-text",
        input=documents
    )

    embeddings = []

    for i, (text, embedding) in enumerate(zip(documents, response["embeddings"])):
        embeddings.append({
            'chunk_id': i,
            'text': text,
            'embedding': embedding
        })
    return embeddings

