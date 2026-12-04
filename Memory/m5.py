"""
05_entity_memory.py
---------------------
ConversationEntityMemory: extracts and tracks structured FACTS about
specific entities mentioned in conversation (people, places, projects),
rather than storing/summarizing the whole conversation.

Grows with the number of distinct entities mentioned, not with the
number of turns -- useful for fact-heavy, CRM-like assistants.

Run:
    export OPENAI_API_KEY="sk-..."
    python 05_entity_memory.py
"""

from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationChain

from langchain_classic.memory import ConversationEntityMemory
from langchain_classic.memory.prompt import (
    ENTITY_MEMORY_CONVERSATION_TEMPLATE,
)
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

memory = ConversationEntityMemory(llm=llm)

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    prompt=ENTITY_MEMORY_CONVERSATION_TEMPLATE,  # special prompt that surfaces entity facts
    verbose=False,
)

turns = [
    "My colleague Raj is a backend engineer who loves FastAPI.",
    "Raj is currently working on a project called Orion, a logistics platform.",
    "My other colleague Meera is a designer who recently joined Orion too.",
    "What do you know about Raj and Orion?",
]

for turn in turns:
    response = conversation.predict(input=turn)
    print(f"USER: {turn}")
    print(f"BOT : {response}\n")

print("---- EXTRACTED ENTITY STORE ----")
# entity_store.store holds a dict: {"Raj": "...", "Orion": "...", "Meera": "..."}
print(memory.entity_store.store)