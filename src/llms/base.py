from langchain_community.llms import ollama
from langchain_community.embeddings import OllamaEmbeddings

model = ollama(
    model="qwen3:8b",
    base_url="http://localhost:11434/",
    temperature=0.1
)

embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest",
    base_url="http://localhost:11434/"
)