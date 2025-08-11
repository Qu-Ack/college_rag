from os import listdir
from os.path import isfile, join
import pymupdf
import chunks


PROJECT_PATH="/home/quack/rag/college_cacs_rules"

input_path = join(PROJECT_PATH, "input")

onlyfiles = [join(input_path, f) for f in listdir(input_path) if isfile(join(input_path, f))]

print(onlyfiles)

for file in onlyfiles:
    doc = pymupdf.open(file)
    for page in doc:
        page_object = page.get_textpage()
        text = page_object.extractText()
        chunks.split_text_into_paragraphs(text)


for document in chunks.documents:
    print('\n')
    print('\n')
    print(document)
    print('------------------------------------------')
    print('------------------------------------------')









