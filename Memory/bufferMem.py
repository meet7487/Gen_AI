"""
01_buffer_memory.py
--------------------
ConversationBufferMemory: stores the ENTIRE conversation verbatim and
re-sends all of it on every call. Simple, zero information loss, but
unbounded growth in tokens/cost.

Run:
    export OPENAI_API_KEY="sk-..."
    python 01_buffer_memory.py
"""
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationChain

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# return_messages=True keeps history as a list of Message objects
# (recommended for chat models, vs. a single concatenated string).
memory = ConversationBufferMemory(return_messages=True)

conversation = ConversationChain(llm=llm, memory=memory)
turns = [
    "Hi, I'm Aditi and I'm learning generative AI.",
    "I just finished learning LangChain basics.",
    "What's my name and what am I currently learning?",
]

for turn in turns:
    response = conversation.predict(input=turn)
    print(f"USER: {turn}")
    print(f"BOT : {response}\n")

# Inspect exactly what is being stored / resent every turn
print("---- RAW MEMORY CONTENTS ----")
print(memory.load_memory_variables({}))

# NOTE: Every additional turn makes this list longer -> token cost grows
# linearly with conversation length. Fine for short chats, risky for long ones.