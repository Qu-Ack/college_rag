from os import listdir
from os.path import isfile, join

import chunks
from embedding import embedDocuments, embedQuery
from input import process_input_files
import rag

PROJECT_PATH="/home/quack/rag/college_cacs_rules"

input_path = join(PROJECT_PATH, "input")

onlyfiles = [join(input_path, f) for f in listdir(input_path) if isfile(join(input_path, f))]

query = "who can be a president?"

def rag_process():
    process_input_files(onlyfiles)
    document_embeddings = embedDocuments(chunks.documents)
    query_embedding = embedQuery(query)
    results = rag.find_top_k_similar(query_embedding, document_embeddings)
    for res in results:
        chunk_id = res["chunk_id"]
        score = res["similarity_score"]
        print(f"{chunk_id} has similarity score {score}")






rag_process()




















