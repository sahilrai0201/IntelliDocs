
from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI()

# Define request body structure
class Document(BaseModel):
    name: str

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to IntelliDocs API"}

# GET endpoint
@app.get("/api/documents")
def get_documents():
    return {
        "documents": [
            {"id": 1, "name": "Python.pdf"},
            {"id": 2, "name": "AI_Notes.pdf"}
        ]
    }

# POST endpoint
@app.post("/api/documents")
def add_document(document: Document):
    return {
        "message": "Document received successfully",
        "document_name": document.name
    }
