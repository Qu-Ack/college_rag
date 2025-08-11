import re

documents = []

def split_text_into_paragraphs(text: str):
    chunks = re.split(r'\n(?=[A-Za-z ]+:\n)', text)
    
    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]
    for chunk in chunks:
        documents.append(chunk)

