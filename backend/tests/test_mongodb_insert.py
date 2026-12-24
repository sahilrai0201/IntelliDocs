from app.database.mongodb import document_collection

sample_document = {
    "document_id": "test_doc_001",
    "filename": "AI_Notes.pdf",
    "page_number": 1,
    "chunk_index": 0,
    "text": "Artificial Intelligence enables machines to perform tasks that require human intelligence.",
    "embedding": [0.1] * 384
}

result = document_collection.insert_one(sample_document)

print("Document inserted successfully!")
print("Inserted ID:", result.inserted_id)