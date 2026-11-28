from fastembed import TextEmbedding

model = TextEmbedding()

documents = [
    "Python is a programming language",
    "RAG uses retrieval",
    "Vector databases store embeddings"
]

embeddings = list(model.embed(documents))

for text, embedding in zip(documents, embeddings):
    print(text)
    print(embedding[:10])