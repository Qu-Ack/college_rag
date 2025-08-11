from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def find_top_k_similar(query_embedding, chunk_embeddings, k=5):
    query_vec = np.array(query_embedding).reshape(1, -1)
    doc_embeddings = np.array([item['embedding'] for item in chunk_embeddings])
    
    similarities = cosine_similarity(query_vec, doc_embeddings)[0]
    
    top_k_indices = np.argsort(similarities)[::-1][:k]
    
    results = []
    for idx in top_k_indices:
        results.append({
            'chunk_id': chunk_embeddings[idx]['chunk_id'],
            'text': chunk_embeddings[idx]['text'],
            'similarity_score': similarities[idx],
            'embedding': chunk_embeddings[idx]['embedding']
        })
    
    return results

def rag(results):
    answer = [] 





