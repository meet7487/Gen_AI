import os
from dotenv import load_dotenv
from pymongo import MongoClient

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_mongodb import MongoDBAtlasVectorSearch

load_dotenv()

loader=PyPDFLoader("cv.pdf")


documents=loader.load()


text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs=text_splitter.split_documents(documents)

embeddings=OpenAIEmbeddings(
    api_key=os.getenv("OPENAI_API_KEY")
)

client=MongoClient("mongodb+srv://admin:admin@cluster0.lswqxpn.mongodb.net/?appName=Cluster0")


db =client["RAG"]
collection=db["documents"]

for doc in docs:
    embedding=embeddings.embed_query(doc.page_content)
    document_data={
        "text":doc.page_content,
        "embedding":embedding
    }
    collection.insert_one(document_data)

print("******************* Document Inserted *******************")




















# import os
# from dotenv import load_dotenv
# from pymongo import MongoClient

# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
# from langchain_mongodb import MongoDBAtlasVectorSearch

# load_dotenv()

# MONGODB_URI = os.getenv("MONGODB_URI")
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# if not MONGODB_URI:
#     raise Exception("MONGODB_URI not found")

# if not OPENAI_API_KEY:
#     raise Exception("OPENAI_API_KEY not found")

# # -----------------------------
# # Load PDF
# # -----------------------------
# loader = PyPDFLoader("cv.pdf")
# documents = loader.load()

# print(f"\nLoaded {len(documents)} pages.")

# # -----------------------------
# # Split Documents
# # -----------------------------
# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=500,
#     chunk_overlap=100
# )

# docs = splitter.split_documents(documents)

# print(f"Created {len(docs)} chunks.")

# # -----------------------------
# # Embeddings
# # -----------------------------
# embeddings = OpenAIEmbeddings(
#     model="text-embedding-3-small",
#     api_key=OPENAI_API_KEY
# )

# # -----------------------------
# # MongoDB
# # -----------------------------
# client = MongoClient(MONGODB_URI)

# collection = client["RAG"]["documents"]

# collection.delete_many({})

# print("Old documents deleted.")

# # -----------------------------
# # Vector Store
# # -----------------------------
# vector_store = MongoDBAtlasVectorSearch(
#     collection=collection,
#     embedding=embeddings,
#     index_name="vector_index"
# )

# vector_store.add_documents(docs)

# print("\nDocuments inserted successfully.")
# print("Total Documents:", collection.count_documents({}))