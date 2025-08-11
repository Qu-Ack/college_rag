import re

documents = []

def split_text_into_paragraphs(text: str):
    chunks = re.split(r'(?=Q\d+)', text)
    
    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]
    
    for question in chunks:
        documents.append(question)

