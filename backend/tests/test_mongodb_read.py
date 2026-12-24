from app.database.mongodb import document_collection

document = document_collection.find_one({
    "document_id": "test_doc_001"
})

if document:
    print("Document found!")
    print("Filename:", document["filename"])
    print("Text:", document["text"])
    print("Page number:", document["page_number"])
    print("Embedding dimensions:", len(document["embedding"]))

else:
    print("Document not found!")