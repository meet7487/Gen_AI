"""
02_window_memory.py
-------------------
ConversationBufferWindowMemory keeps only the last k conversation
exchanges (Human + AI). Older conversations are removed completely.

Install:
    pip install -U langchain langchain-openai python-dotenv

Run:
    python 02_window_memory.py
"""

import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferWindowMemory

# ---------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY not found. Please add it to your .env file."
    )

# ---------------------------------------------------
# Initialize LLM
# ---------------------------------------------------

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3,
    api_key=api_key,
)

# ---------------------------------------------------
# Window Memory
# Keeps only last 2 Human-AI exchanges
# ---------------------------------------------------

memory = ConversationBufferWindowMemory(
    k=2,
    return_messages=True,
)

# ---------------------------------------------------
# Conversation Chain
# ---------------------------------------------------

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True,
)

# ---------------------------------------------------
# Conversation
# ---------------------------------------------------

turns = [
    "My favorite programming language is Python.",
    "My favorite color is Blue.",
    "I live in Mumbai.",
    "What's my favorite programming language?",
]

for i, turn in enumerate(turns, start=1):
    print("=" * 60)
    print(f"Turn {i}")
    print(f"USER : {turn}")

    response = conversation.predict(input=turn)

    print(f"BOT  : {response}")

# ---------------------------------------------------
# Show Current Memory Window
# ---------------------------------------------------

print("\n" + "=" * 60)
print("CURRENT MEMORY WINDOW")
print("=" * 60)

memory_variables = memory.load_memory_variables({})

for message in memory_variables["history"]:
    print(f"{message.type.upper():>5} : {message.content}")