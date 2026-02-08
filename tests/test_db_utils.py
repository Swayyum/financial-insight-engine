import pytest
from unittest.mock import MagicMock, patch
import sys
import os

# Add parent directory to path to import db_utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_utils import add_document_to_collection, query_collection

@pytest.fixture
def mock_chroma_client():
    with patch('db_utils.get_client') as mock_get_client:
        mock_client = MagicMock()
        mock_collection = MagicMock()
        mock_client.get_or_create_collection.return_value = mock_collection
        mock_get_client.return_value = mock_client
        yield mock_collection

def test_add_document_to_collection(mock_chroma_client):
    documents = ["doc1", "doc2"]
    metadatas = [{"page": 1}, {"page": 2}]
    
    ids = add_document_to_collection(documents, metadatas)
    
    assert len(ids) == 2
    mock_chroma_client.add.assert_called_once()
    call_args = mock_chroma_client.add.call_args[1]
    assert call_args['documents'] == documents
    assert call_args['metadatas'] == metadatas
    assert len(call_args['ids']) == 2

def test_query_collection(mock_chroma_client):
    mock_chroma_client.query.return_value = {
        'documents': [['doc1']],
        'metadatas': [[{'page': 1}]]
    }
    
    results = query_collection("query")
    
    mock_chroma_client.query.assert_called_once()
    assert results['documents'][0][0] == 'doc1'
