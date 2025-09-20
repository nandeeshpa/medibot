from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize Pinecone
pc = Pinecone(api_key=os.environ.get('PINECONE_API_KEY'))

index_name = "medicalbot"

# Check existing indexes
existing_indexes = pc.list_indexes()
print(f"Existing indexes: {[idx.name for idx in existing_indexes]}")

# Create index if it doesn't exist
if index_name not in [idx.name for idx in existing_indexes]:
    print(f"Creating index '{index_name}'...")
    pc.create_index(
        name=index_name,
        dimension=384,  # sentence-transformers/all-MiniLM-L6-v2 dimension
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )
    print(f"Index '{index_name}' created successfully!")
else:
    print(f"Index '{index_name}' already exists.")

# Get index info
index = pc.Index(index_name)
print(f"Index stats: {index.describe_index_stats()}")