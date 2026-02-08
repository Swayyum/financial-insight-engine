from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "RAG API is running"}

@patch('main.add_document_to_collection')
def test_upload_document(mock_add_doc):
    mock_add_doc.return_value = ["id1"]
    
    files = {'file': ('test.txt', b'content', 'text/plain')}
    response = client.post("/upload", files=files)
    
    assert response.status_code == 200
    assert response.json()['status'] == 'success'
    assert response.json()['doc_ids'] == ["id1"]

@patch('main.query_collection')
@patch('main.query_ollama')
def test_query_rag(mock_ollama, mock_query):
    mock_query.return_value = {
        'documents': [['doc1']],
        'metadatas': [[{'filename': 'test.txt', 'page': 1}]]
    }
    mock_ollama.return_value = "AI Answer"
    
    response = client.post("/query", json={"query": "test"})
    
    assert response.status_code == 200
    data = response.json()
    assert data['answer'] == "AI Answer"
    assert "test.txt (Page 1)" in data['context'][0]
