"""
03_summary_memory.py
---------------------
ConversationSummaryMemory: after every turn, an LLM call rewrites a
running SUMMARY of the conversation so far. Only this summary (not raw
messages) is sent as context on the next turn -> near-constant token
cost regardless of conversation length, at the price of some lossy detail
and one extra LLM call per turn.

Run:
    export OPENAI_API_KEY="sk-..."
    python 03_summary_memory.py
"""

from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationSummaryMemory
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# The same (or a cheaper) LLM is used internally to generate/update the summary.
memory = ConversationSummaryMemory(llm=llm)

conversation = ConversationChain(llm=llm, memory=memory, verbose=False)

turns = [
    "Hi, I'm planning a 10-day trip to Japan in March with a budget of $2000.",
    "I'm most interested in Tokyo and Kyoto, and I love street food.",
    "I don't want to do any skiing or winter sports.",
    "Can you summarize what you know about my trip so far?",
]

for turn in turns:
    response = conversation.predict(input=turn)
    print(f"USER: {turn}")
    print(f"BOT : {response}\n")

print("---- RUNNING SUMMARY STORED IN MEMORY ----")
print(memory.load_memory_variables({}))

# Notice: the raw exact wording ("$2000", "10-day") may get paraphrased
# or dropped over many more turns -- that's the summarization trade-off.