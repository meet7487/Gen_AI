# """
# 02_window_memory.py
# --------------------
# ConversationBufferWindowMemory keeps only the last `k`
# human/AI exchanges.

# This example also:
# 1. Prints the current memory window.
# 2. Generates a summary of the current window.

# Install:
#     pip install -U langchain langchain-openai python-dotenv

# Run:
#     python 02_window_memory.py
# """

# import os
# from dotenv import load_dotenv

# from langchain_openai import ChatOpenAI
# from langchain_classic.chains import ConversationChain
# from langchain_classic.memory import ConversationBufferWindowMemory

# # ----------------------------------------------------
# # Load Environment Variables
# # ----------------------------------------------------

# load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

# print(f"API Key Loaded: {'Yes' if api_key else 'No'}")

# # ----------------------------------------------------
# # LLM
# # ----------------------------------------------------

# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0.3,
# )

# # ----------------------------------------------------
# # Window Memory
# # Keeps only the last 2 Human-AI conversations
# # ----------------------------------------------------

# memory = ConversationBufferWindowMemory(
#     k=2,
#     return_messages=True
# )

# conversation = ConversationChain(
#     llm=llm,
#     memory=memory,
#     verbose=False
# )

# # ----------------------------------------------------
# # Conversation
# # ----------------------------------------------------

# turns = [
#     "My favorite programming language is Python.",
#     "My favorite color is blue.",
#     "I live in Mumbai.",
#     "What's my favorite programming language?"
# ]

# for turn in turns:
#     response = conversation.predict(input=turn)

#     print("=" * 70)
#     print(f"USER : {turn}")
#     print(f"BOT  : {response}")

# # ----------------------------------------------------
# # Print Current Memory Window
# # ----------------------------------------------------

# print("\n")
# print("=" * 70)
# print("CURRENT WINDOW MEMORY")
# print("=" * 70)

# history = memory.load_memory_variables({})["history"]

# for msg in history:
#     role = "USER" if msg.type == "human" else "AI"
#     print(f"\n{role}:")
#     print(msg.content)

# # ----------------------------------------------------
# # Convert Window Memory into Plain Text
# # ----------------------------------------------------

# conversation_text = ""

# for msg in history:
#     role = "User" if msg.type == "human" else "Assistant"
#     conversation_text += f"{role}: {msg.content}\n"

# # ----------------------------------------------------
# # Generate Summary
# # ----------------------------------------------------

# summary_prompt = f"""
# Summarize the following conversation in 3-4 concise lines.

# Conversation:

# {conversation_text}
# """

# summary = llm.invoke(summary_prompt)

# print("\n")
# print("=" * 70)
# print("SUMMARY OF CURRENT WINDOW")
# print("=" * 70)
# print(summary.content)










"""
02_window_memory.py
--------------------
ConversationBufferWindowMemory: keeps only the last `k` exchanges
(a sliding window). Bounded cost, but older context is dropped entirely
with no summarization -- a hard cutoff.

Run:
    export OPENAI_API_KEY="sk-..."
    python 02_window_memory.py
"""

from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferWindowMemory
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# k=2 -> only the last 2 human/AI exchanges are kept in context
memory = ConversationBufferWindowMemory(k=2, return_messages=True)

conversation = ConversationChain(llm=llm, memory=memory, verbose=True)

turns = [
    "My favorite programming language is Python.",          # turn 1 (will be dropped later)
    "My favorite color is blue.",                            # turn 2
    "I live in Mumbai.",                                      # turn 3
    "What's my favorite programming language?", 
    "What's my favorite color?"              # turn 4 -> should FAIL to recall (out of window)
]

for turn in turns:
    response = conversation.predict(input=turn)
    print(f"USER: {turn}")
    print(f"BOT : {response}\n")

print("---- WHAT'S CURRENTLY IN THE WINDOW ----")
print(memory.load_memory_variables({}))

# Try this: increase k to 4 and re-run -> the model will correctly recall
# the favorite language because it's still inside the window.