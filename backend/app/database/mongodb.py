import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables from .env
load_dotenv()

# Read MongoDB URI
MONGODB_URI = os.getenv("MONGODB_URI")

# Create MongoDB client
client = MongoClient(MONGODB_URI)

# Select database
database = client["intellidocs"]

# Select collection
document_collection = database["document_chunks"]