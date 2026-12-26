from app.database.mongodb import document_collection

def store_document_chunks(chunks):

    # Handle empty chunk lists
    if not chunks:
        return 0

    # Insert all chunks into MongoDB
    result = document_collection.insert_many(chunks)

    # Return the number of inserted documents
    return len(result.inserted_ids)
