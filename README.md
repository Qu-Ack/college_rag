# COLLEGE RAG



## TERMS

###### DOCUMENT
- it's not one pdf, we will divide the pdf into chunks of let's say 200 words that will be one document. 

so one pdf could be made of 100 documents


## TODO 

- [ x ] read pdf documents and convert them to text
- [ x ] break the document into chunks
- [] pass them through a encoder and store in a vector db
- [] make a system to take input from user
- [ x ] break that query into vector encodings  
- [ x ] match the query vector with the vector db to find the top k relevant documents. 
- [] append each document's text with the query and pass it to llm 
- [] do it for each k relevant documents. 
- [] weight the probability distribution by the relevance score of each document and sum
- [] pick the highest one and append it to the output string
















