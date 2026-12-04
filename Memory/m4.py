"""
04_summary_buffer_memory.py
-----------------------------
ConversationSummaryBufferMemory: HYBRID of buffer + summary.

- Keeps the most recent messages VERBATIM, up to `max_token_limit` tokens.
- Once that budget is exceeded, the OLDEST messages are rolled into a
  running summary instead of being dropped outright.

This is usually the best default for production chatbots: recent turns
stay precise (good for follow-ups), older turns are compressed (not lost).

Run:
    export OPENAI_API_KEY="sk-..."
    python 04_summary_buffer_memory.py
"""

from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationSummaryBufferMemory
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# max_token_limit caps how many tokens of RAW recent messages are kept
# before older ones get folded into the summary.

memory = ConversationSummaryBufferMemory(llm=llm, max_token_limit=30)

conversation = ConversationChain(llm=llm, memory=memory, verbose=False)

turns = [
    "I'm building a personal finance app called 'Wealthly'.",
    "It tracks expenses, budgets, and investment portfolios.",
    "The tech stack is React Native for mobile and FastAPI for backend.",
    "I'm currently stuck on designing the database schema for transactions.",
    "What's the name of my app and what backend framework am I using?",
]

for turn in turns:
    response = conversation.predict(input=turn)
    print(f"USER: {turn}")
    print(f"BOT : {response}\n")

print("---- CURRENT MEMORY STATE (summary + recent raw buffer) ----")
print(memory.load_memory_variables({})["history"])

# Try lowering max_token_limit further (e.g. to 30) and re-running to see
# more aggressive summarization kick in earlier.