import pymupdf
import chunks

def process_input_files(files : list[str]) -> None:
    for file in files:
        if file.endswith(".pdf"):
            print("pdf file")
            process_pdf_file(file)
        elif file.endswith(".txt"):
            print("txt file")
            process_text_file(file)
    return None



def process_pdf_file(file: str) -> None:
    doc = pymupdf.open(file) 

    for page in doc:
        page_obj = page.get_textpage()
        text = page_obj.extractText()
        chunks.split_text_into_paragraphs(text)

    return None


def process_text_file(file: str) -> None:
    f = open(file)
    text = f.read()
    chunks.split_text_into_paragraphs(text)

    return None

