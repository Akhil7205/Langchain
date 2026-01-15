from langchain_huggingface import HuggingFaceEmbeddings
import os
from dotenv import load_dotenv
load_dotenv()
api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    huggingfacehub_api_token=api_token
)
text = ["Hello world", "Langchain is great!", "Embeddings are useful."]
embedding_vectors = embeddings.embed_documents(text)
for i, vector in enumerate(embedding_vectors):
    print(f"Text: {text[i]}\nEmbedding Vector: {vector}\n")
query = "What is Langchain?"
query_vector = embeddings.embed_query(query)
print(f"Query: {query}\nEmbedding Vector: {query_vector}\n")
