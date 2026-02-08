from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from db_utils import add_document_to_collection, query_collection, query_ollama
import shutil
import os
from pypdf import PdfReader
import io

app = FastAPI(title="RAG API", description="A simple RAG API using FastAPI, ChromaDB, and Ollama")

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str
    context: list

@app.post("/upload", summary="Upload a document to the knowledge base")
async def upload_document(file: UploadFile = File(...)):
    try:
        content = await file.read()
        filename = file.filename
        documents = []
        metadatas = []

        if filename.endswith(".pdf"):
            pdf_reader = PdfReader(io.BytesIO(content))
            for i, page in enumerate(pdf_reader.pages):
                text = page.extract_text()
                if text.strip():
                    documents.append(text)
                    metadatas.append({"filename": filename, "page": i + 1})
        else:
            text_content = content.decode("utf-8")
            documents.append(text_content)
            metadatas.append({"filename": filename, "page": 1})
        
        # Add to Chroma
        if documents:
            doc_ids = add_document_to_collection(documents, metadatas)
            return {"status": "success", "doc_ids": doc_ids, "filename": filename}
        else:
             return {"status": "error", "message": "No text content found"}
             
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/query", response_model=QueryResponse, summary="Query the RAG system")
async def query_rag(request: QueryRequest):
    try:
        # 1. Retrieve relevant documents
        results = query_collection(request.query)
        documents = results['documents'][0] # List of strings
        metadatas = results['metadatas'][0] # List of dicts
        
        # 2. Construct Prompt
        context_text = ""
        for i, doc in enumerate(documents):
            context_text += f"Source {i+1}:\n{doc}\n\n"
            
        prompt = f"Using the following context, answer the question:\n\nContext:\n{context_text}\n\nQuestion: {request.query}"
        
        # 3. Query Ollama
        answer = query_ollama(prompt)
        
        # 4. Construct Citations
        citations = []
        for meta in metadatas:
            citations.append(f"{meta.get('filename', 'Unknown')} (Page {meta.get('page', 'Unknown')})")

        return QueryResponse(answer=answer, context=citations)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/", summary="Health Check")
async def root():
    return {"message": "RAG API is running"}
