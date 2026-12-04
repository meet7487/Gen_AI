import math
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

load_dotenv()

# ─────────────────────────────────────
# TOOLS
# ─────────────────────────────────────

@tool
def add(a: float, b: float) -> float:
    """Adds two numbers together."""
    return a + b

@tool
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers together."""
    return a * b

@tool
def celsius_to_f(celsius: float) -> float:
    """Converts a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32

@tool
def km_to_miles(km: float) -> float:
    """Converts a distance in kilometres to miles."""
    return round(km * 0.621371, 4)

@tool
def circle_area(radius: float) -> float:
    """Calculates the area of a circle given its radius."""
    return round(math.pi * radius ** 2, 4)

tools = [add, multiply, celsius_to_f, km_to_miles, circle_area]

# ─────────────────────────────────────
# CREATE AGENT  (= AgentExecutor in 1.x)
# No tool_map needed — agent handles
# tool calling automatically
# ─────────────────────────────────────

llm   = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent = create_agent(
    llm,
    tools=tools,
    system_prompt="You are a helpful math and unit conversion assistant.",
)


while True:
    query = input("You: ").strip()

    if query.lower() in ("quit", "exit", "bye"):
        print("Bye! 👋")
        break

    if not query:
        continue

    result = agent.invoke({"messages": [("human", query)]})
    print(result["messages"][-1].content)

















# import math
# from dotenv import load_dotenv
# from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
# from langchain_core.tools import tool
# from langchain_openai import ChatOpenAI

# load_dotenv()

# # ─────────────────────────────────────
# # TOOLS
# # ─────────────────────────────────────

# @tool
# def add(a: float, b: float) -> float:
#     """Adds two numbers together."""
#     return a + b

# @tool
# def multiply(a: float, b: float) -> float:
#     """Multiplies two numbers together."""
#     return a * b

# @tool
# def celsius_to_f(celsius: float) -> float:
#     """Converts a temperature from Celsius to Fahrenheit."""
#     return (celsius * 9 / 5) + 32

# @tool
# def km_to_miles(km: float) -> float:
#     """Converts a distance in kilometres to miles."""
#     return round(km * 0.621371, 4)

# @tool
# def circle_area(radius: float) -> float:
#     """Calculates the area of a circle given its radius."""
#     return round(math.pi * radius ** 2, 4)

# tools = [add, multiply, celsius_to_f, km_to_miles, circle_area]

# # ─────────────────────────────────────
# # REACT PROMPT
# # These 4 variables are required:
# #   {tools}            — tool descriptions injected automatically
# #   {tool_names}       — tool names injected automatically
# #   {input}            — the user's question
# #   {agent_scratchpad} — the reasoning steps so far
# # ─────────────────────────────────────

# SYSTEM_PROMPT = "You are a helpful math and unit conversion assistant."

# # ─────────────────────────────────────
# # AGENT EXECUTOR
# # ─────────────────────────────────────

# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# tool_registry = {tool.name: tool for tool in tools}
# llm_with_tools = llm.bind_tools(tools)


# def run_agent(query: str) -> str:
#     messages = [
#         SystemMessage(content=SYSTEM_PROMPT),
#         HumanMessage(content=query),
#     ]
#     response = llm_with_tools.invoke(messages)
#     messages.append(response)

#     if not response.tool_calls:
#         return response.content

#     for tool_call in response.tool_calls:
#         selected_tool = tool_registry[tool_call["name"]]
#         tool_result = selected_tool.invoke(tool_call["args"])
#         messages.append(
#             ToolMessage(
#                 content=str(tool_result),
#                 tool_call_id=tool_call["id"],
#             )
#         )

#     final_response = llm_with_tools.invoke(messages)
#     return final_response.content

# while True:
#     query = input("You: ").strip()

#     if query.lower() in ("quit", "exit", "bye"):
#         print("Bye! ")
#         break

#     if not query:
#         continue

#     print(f"\nFinal Answer: {run_agent(query)}\n")
