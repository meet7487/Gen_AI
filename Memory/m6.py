"""
06_vector_store_memory.py
----------------------------
python -m pip install faiss-cpu

VectorStoreRetrieverMemory: TRUE long-term, cross-session memory.

Every past message/fact is embedded and stored in a vector database
(FAISS here, runs locally - no external DB needed). On each new turn,
we semantically search for the most relevant past snippets and inject
ONLY those into the prompt -- regardless of how long ago they were said.

This is the closest pattern to "give my chatbot a persistent memory
that survives across sessions."

Run:
    export OPENAI_API_KEY="sk-..."
    pip install faiss-cpu
    python 06_vector_store_memory.py
"""

import faiss
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_classic.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import VectorStoreRetrieverMemory
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# --- Set up an empty FAISS index to act as our long-term memory store ---
embedding_size = 1536  # dimension of text-embedding-3-small
index = faiss.IndexFlatL2(embedding_size)
vectorstore = FAISS(embeddings, index, InMemoryDocstore({}), {})

# k=2 -> only the 2 most semantically relevant past snippets are retrieved per turn
retriever = vectorstore.as_retriever(search_kwargs=dict(k=2))
memory = VectorStoreRetrieverMemory(retriever=retriever)

# --- Seed the memory with some "long-term" facts as if from earlier sessions ---
memory.save_context(
    {"input": "What's my favorite cuisine?"},
    {"output": "User said their favorite cuisine is Japanese food, especially ramen."},
)
memory.save_context(
    {"input": "What's my job?"},
    {"output": "User is a backend engineer working primarily with Python and FastAPI."},
)
memory.save_context(
    {"input": "What's my weekend hobby?"},
    {"output": "User enjoys hiking on weekends, especially in the Western Ghats."},
)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

prompt_template = """You are a helpful assistant with long-term memory of the user.
Relevant facts retrieved from memory:
{history}

Current conversation:
Human: {input}
AI:"""

PROMPT = PromptTemplate(input_variables=["history", "input"], template=prompt_template)

conversation = ConversationChain(llm=llm, prompt=PROMPT, memory=memory, verbose=False)

# Notice: we never explicitly mentioned "ramen" or "hiking" in THIS session,
# yet the vector store can recall them because they were embedded earlier.
turn = "Can you suggest a restaurant and a weekend activity for me?"
response = conversation.predict(input=turn)
print(f"USER: {turn}")
print(f"BOT : {response}")

print("\n---- WHAT GOT RETRIEVED FOR THIS QUERY ----")
print(memory.load_memory_variables({"prompt": turn})["history"])