import chromadb
from chromadb.config import Settings
import ollama
import os

# Configuration
CHROMA_HOST = os.getenv("CHROMA_HOST", "chroma")
CHROMA_PORT = int(os.getenv("CHROMA_PORT", 8000))
COLLECTION_NAME = "rag_collection"
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://host.docker.internal:11434")

# Initialize Chroma Client
# We use HttpClient to connect to the separate Chroma container
chroma_client = None

def get_client():
    global chroma_client
    if chroma_client is None:
        chroma_client = chromadb.HttpClient(host=CHROMA_HOST, port=CHROMA_PORT)
    return chroma_client

# Configure Ollama Client
client = ollama.Client(host=OLLAMA_HOST)

def get_collection():
    client = get_client()
    return client.get_or_create_collection(name=COLLECTION_NAME)

def add_document_to_collection(documents: list, metadatas: list):
    collection = get_collection()
    import uuid
    # Generate IDs for each document chunk
    doc_ids = [str(uuid.uuid4()) for _ in documents]
    
    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=doc_ids
    )
    return doc_ids

def query_collection(query_text: str, n_results: int = 5):
    collection = get_collection()
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    return results

def query_ollama(prompt: str):
    response = client.chat(model='llama3', messages=[
        {'role': 'user', 'content': prompt},
    ])
    return response['message']['content']
