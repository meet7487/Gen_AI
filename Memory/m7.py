"""
07_modern_runnable_with_history.py
-------------------------------------
The MODERN LangChain idiom (LCEL). The standalone ConversationXMemory
classes used in files 01-05 are legacy/deprecated. The recommended
approach today is to:

  1. Store messages explicitly in a BaseChatMessageHistory (here: in-memory;
     swap for RedisChatMessageHistory / SQLChatMessageHistory for persistence).
  2. Wrap your chain with RunnableWithMessageHistory so history is
     auto-loaded/saved per `session_id`.
  3. Implement YOUR OWN trimming/summarizing strategy using `trim_messages`
     (this replaces window/buffer memory) or your own summarization step
     (this replaces summary memory) -- you get full control instead of a
     black-box memory class.

Run:
    export OPENAI_API_KEY="sk-..."
    python 07_modern_runnable_with_history.py
"""

from langchain_openai import ChatOpenAI
from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import trim_messages
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# ---- 1. In-memory store of chat histories, keyed by session_id ----
# In production, replace this dict + InMemoryChatMessageHistory with
# RedisChatMessageHistory(session_id=..., url=...) or similar for persistence.
store: dict[str, BaseChatMessageHistory] = {}


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


# ---- 2. Token-based trimming = the modern equivalent of Window/Buffer memory ----
# Keeps only the most recent messages that fit in `max_tokens`, always keeping
# the system message if present.
trimmer = trim_messages(
    max_tokens=900,            # tune this to your model's context budget
    strategy="last",            # keep the most recent messages
    token_counter=llm,
    include_system=True,
    start_on="human",           # ensure trimmed history starts cleanly on a human turn
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful, concise assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ]
)

# Pipe: trim history -> build prompt -> call LLM
chain = (
    RunnablePassthrough.assign(history=lambda x: trimmer.invoke(x["history"]))
    | prompt
    | llm
)

# ---- 3. Wrap with RunnableWithMessageHistory for automatic load/save ----
chain_with_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history",
)

config = {"configurable": {"session_id": "user-123"}}

turns = [
    "Hi, I'm Aditi.",
    "I'm learning about memory optimization in LangChain.",
    "What's my name?",
]

for turn in turns:
    response = chain_with_history.invoke({"input": turn}, config=config)
    print(f"USER: {turn}")
    print(f"BOT : {response.content}\n")

print("---- FULL STORED HISTORY (untrimmed, for this session) ----")
for msg in store["user-123"].messages:
    print(f"{msg.type}: {msg.content}")

# Key idea: `store` keeps the FULL untouched history (good for logs/audit),
# while `trimmer` decides what subset is actually sent to the LLM each call.
# Swap `trim_messages` for a custom summarization function to replicate
# ConversationSummaryMemory / ConversationSummaryBufferMemory behavior.