"""
08_combined_advanced_example.py
-----------------------------------
PRODUCTION-STYLE ARCHITECTURE: combine short-term + long-term memory.

  - SHORT-TERM (this session): trimmed/summarized recent messages,
    kept precise for natural follow-up questions.
  - LONG-TERM (across sessions): a vector store of durable facts about
    the user, retrieved only when semantically relevant.

Flow per turn:
  1. Retrieve relevant long-term facts for the current input (vector search).
  2. Combine: [long-term facts] + [trimmed short-term history] + [current input].
  3. Call the LLM.
  4. After the response, optionally extract any new durable facts and
     write them into long-term memory (simplified here as manual saves;
     in production this is often a small "fact extraction" LLM call).

Run:
    export OPENAI_API_KEY="sk-..."
    pip install faiss-cpu
    python 08_combined_advanced_example.py
    
"""

import faiss
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import trim_messages, HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

# api_key = os.getenv("OPEN_AI_APIKEY")

print(os.getenv("OPEN_AI_APIKEY"))

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# ---------- LONG-TERM MEMORY (vector store, survives across sessions) ----------
embedding_size = 1536
index = faiss.IndexFlatL2(embedding_size)
long_term_store = FAISS(embeddings, index, InMemoryDocstore({}), {})

# Seed with facts as if saved in a previous session
long_term_store.add_texts([
    "User's name is Aditi. Aditi works as a backend engineer.",
    "Aditi prefers concise, code-first explanations over long prose.",
    "Aditi is learning generative AI and currently studying LangChain memory systems.",
])


def get_long_term_context(query: str, k: int = 2) -> str:
    docs = long_term_store.similarity_search(query, k=k)
    return "\n".join(d.page_content for d in docs)


# ---------- SHORT-TERM MEMORY (this session only, trimmed) ----------
short_term = InMemoryChatMessageHistory()

trimmer = trim_messages(
    max_tokens=150,
    strategy="last",
    token_counter=llm,
    start_on="human",
)


def chat_turn(user_input: str) -> str:
    # 1. Pull relevant long-term facts for THIS specific input
    long_term_context = get_long_term_context(user_input)

    # 2. Get trimmed recent short-term history
    recent_history = trimmer.invoke(short_term.messages)

    # 3. Build the final prompt manually, combining both memory layers
    system_msg = (
        "You are a helpful assistant. Known long-term facts about the user:\n"
        f"{long_term_context}\n\n"
        "Use these facts naturally; don't repeat them verbatim unless asked."
    )

    messages = [("system", system_msg)] + [
        (m.type, m.content) for m in recent_history
    ] + [("human", user_input)]

    response = llm.invoke(messages)

    # 4. Update short-term memory with this exchange
    short_term.add_message(HumanMessage(content=user_input))
    short_term.add_message(AIMessage(content=response.content))

    return response.content


if __name__ == "__main__":
    turns = [
        "Hey, can you remind me what I'm currently studying?",
        "Cool. Can you explain summary-buffer memory in 2 lines, code-first style?",
        "What's a good next topic after this?",
    ]

    for turn in turns:
        reply = chat_turn(turn)
        print(f"USER: {turn}")
        print(f"BOT : {reply}\n")

    # Note how the bot knows Aditi's name, role, and learning topic from
    # LONG-TERM memory (seeded earlier, not said in this session), while
    # also correctly tracking the live back-and-forth via SHORT-TERM memory.