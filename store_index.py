from src.helper import load_pdf_file, text_split, download_hugging_face_embeddings
from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore
from dotenv import load_dotenv
import os


load_dotenv()

PINECONE_API_KEY=os.environ.get('PINECONE_API_KEY')
os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY


print("Loading PDF files...")
extracted_data=load_pdf_file(data='Data/')
print(f"Loaded {len(extracted_data)} documents")

print("Splitting text into chunks...")
text_chunks=text_split(extracted_data)
print(f"Created {len(text_chunks)} text chunks")

print("Loading embeddings model...")
embeddings = download_hugging_face_embeddings()


pc = Pinecone(api_key=PINECONE_API_KEY)

index_name = "medicalbot"


# Check if index exists, if not create it
existing_indexes = pc.list_indexes()
if index_name not in [idx.name for idx in existing_indexes]:
    from pinecone import ServerlessSpec
    pc.create_index(
        name=index_name,
        dimension=384, 
        metric="cosine", 
        spec=ServerlessSpec(
            cloud="aws", 
            region="us-east-1"
        ) 
    )
    print(f"Created index: {index_name}")
else:
    print(f"Index {index_name} already exists")

# Embed each chunk and upsert the embeddings into your Pinecone index.
print(f"Processing {len(text_chunks)} text chunks...")
docsearch = PineconeVectorStore.from_documents(
    documents=text_chunks,
    index_name=index_name,
    embedding=embeddings, 
)
print("Documents successfully indexed!")