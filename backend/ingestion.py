import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

# We will use Gemini embeddings. Ensure GOOGLE_API_KEY is in .env
def ingest_documents():
    print("Loading documents...")
    data_dir = "data_sources"
    all_docs = []
    for filename in os.listdir(data_dir):
        if filename.endswith(".txt"):
            filepath = os.path.join(data_dir, filename)
            loader = TextLoader(filepath)
            all_docs.extend(loader.load())
            
    print(f"Loaded {len(all_docs)} documents. Splitting...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(all_docs)
    
    print(f"Created {len(docs)} chunks. Generating embeddings and storing in FAISS...")
    # Initialize embeddings
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-2")
    
    # Create vector store
    vectorstore = FAISS.from_documents(docs, embeddings)
    
    # Save to disk
    vectorstore.save_local("faiss_index")
    print("Ingestion complete. FAISS index saved to 'faiss_index' directory.")

if __name__ == "__main__":
    if not os.getenv("GOOGLE_API_KEY"):
        print("WARNING: GOOGLE_API_KEY not found in environment. Please set it in .env file.")
    else:
        ingest_documents()
