import os
from dotenv import load_dotenv
from pymongo import MongoClient
from langchain_openai import OpenAIEmbeddings,ChatOpenAI
from langchain_mongodb import MongoDBAtlasVectorSearch

load_dotenv()

client=MongoClient("mongodb+srv://admin:admin@cluster0.lswqxpn.mongodb.net/?appName=Cluster0")


db =client["RAG"]
collection=db["documents"]

embeddings = OpenAIEmbeddings(
    api_key=os.getenv("OPENAI_API_KEY")
)

vector_store=MongoDBAtlasVectorSearch(
    collection = collection,
    embedding=embeddings,
    index_name="rag_index"
)

query = input("Enter Questions...\n")

ans = vector_store.similarity_search(query=query,k=3)

context=" ".join(
    doc.page_content for doc in ans
)

prompt=f""" 
Answer only based on the following context
if answer is not found in the context,say you don't know
Context:{context}
Question:{query}
"""


llm=ChatOpenAI(
    model="gpt-5-mini"
)

response=llm.invoke(prompt)

print("Answer :",response.content)














# import os
# from dotenv import load_dotenv
# from pymongo import MongoClient

# from langchain_openai import ChatOpenAI
# from langchain_openai import OpenAIEmbeddings
# from langchain_mongodb import MongoDBAtlasVectorSearch

# load_dotenv()

# MONGODB_URI = os.getenv("MONGODB_URI")
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# client = MongoClient(MONGODB_URI)

# collection = client["RAG"]["documents"]

# print("Documents in MongoDB :", collection.count_documents({}))

# embeddings = OpenAIEmbeddings(
#     model="text-embedding-3-small",
#     api_key=OPENAI_API_KEY
# )

# vector_store = MongoDBAtlasVectorSearch(
#     collection=collection,
#     embedding=embeddings,
#     index_name="vector_index"
# )

# retriever = vector_store.as_retriever(
#     search_kwargs={
#         "k": 3
#     }
# )

# llm = ChatOpenAI(
#     model="gpt-4.1-mini",
#     temperature=0
# )

# print("\nRAG Ready")

# while True:

#     query = input("\nAsk Question : ")

#     if query.lower() == "exit":
#         break

#     docs = retriever.invoke(query)

#     print("\nRetrieved :", len(docs), "documents")

#     if len(docs) == 0:
#         print("No documents found.")
#         continue

#     context = ""

#     for i, doc in enumerate(docs, 1):

#         print("\n" + "=" * 60)
#         print("Chunk", i)
#         print("=" * 60)

#         print("Metadata :", doc.metadata)
#         print()
#         print(doc.page_content)

#         context += doc.page_content + "\n\n"

#     prompt = f"""
# You are a helpful AI Assistant.

# Use ONLY the context below.

# If the answer is not present in the context, reply exactly:

# I don't know.

# Context:
# {context}

# Question:
# {query}
# """

#     response = llm.invoke(prompt)

#     print("\nAnswer")
#     print("=" * 60)
#     print(response.content)