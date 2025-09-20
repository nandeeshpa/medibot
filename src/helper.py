from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from sentence_transformers import SentenceTransformer


#Extract Data From the PDF File
def load_pdf_file(data):
    loader= DirectoryLoader(data,
                            glob="*.pdf",
                            loader_cls=PyPDFLoader)

    documents=loader.load()

    return documents



#Split the Data into Text Chunks
def text_split(extracted_data):
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=20)
    text_chunks=text_splitter.split_documents(extracted_data)
    return text_chunks



#Download the Embeddings from HuggingFace 
def download_hugging_face_embeddings():
    try:
        print("Downloading embedding model...")
        # First try to download the model directly
        model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        print("Model downloaded successfully")
        
        embeddings=HuggingFaceEmbeddings(
            model_name='sentence-transformers/all-MiniLM-L6-v2',
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )  #this model return 384 dimensions
        return embeddings
    except Exception as e:
        print(f"Error loading sentence-transformers model: {e}")
        print("Trying alternative approach...")
        # Try a simpler approach
        try:
            embeddings=HuggingFaceEmbeddings(
                model_name='all-MiniLM-L6-v2',
                model_kwargs={'device': 'cpu'}
            )
            return embeddings
        except Exception as e2:
            print(f"Alternative model also failed: {e2}")
            raise e2