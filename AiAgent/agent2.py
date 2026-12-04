import math
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

load_dotenv()

# TOOLS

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
# REACT PROMPT
# These 4 variables are required:
#   {tools}            — tool descriptions injected automatically
#   {tool_names}       — tool names injected automatically
#   {input}            — the user's question
#   {agent_scratchpad} — the reasoning steps so far
# ─────────────────────────────────────

prompt = PromptTemplate.from_template("""
You are a helpful math and unit conversion assistant.
Use the tools available to answer the question.

Tools:
{tools}

Use EXACTLY this format:
Question: the input question
Thought: what do I need to do?
Action: tool name (must be one of [{tool_names}])
Action Input: the input to the tool
Observation: result of the tool
... (repeat Thought/Action/Observation if needed)
Thought: I now have the final answer
Final Answer: the answer to the question

Begin!
Question: {input}
Thought:{agent_scratchpad}
""")

# ─────────────────────────────────────
# AGENT EXECUTOR
# ─────────────────────────────────────

llm            = ChatOpenAI(model="gpt-4o-mini", temperature=0)
agent          = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,       # prints every Thought/Action/Observation step
    max_iterations=6,   # stops if loop runs too long
    handle_parsing_errors=True,
)

while True:
    query = input("You: ").strip()

    if query.lower() in ("quit", "exit", "bye"):
        print("Bye! ")
        break

    if not query:
        continue

    result = agent_executor.invoke({"input": query})
    print(f"\nFinal Answer: {result['output']}\n")


















# import math
# from dotenv import load_dotenv
# from langchain_core.messages import HumanMessage, ToolMessage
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
# # CREATE AGENT  (= AgentExecutor in 1.x)
# # No tool_map needed — agent handles
# # tool calling automatically
# # ─────────────────────────────────────

# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# tool_registry = {tool.name: tool for tool in tools}
# llm_with_tools = llm.bind_tools(tools)


# def run_agent(query: str) -> str:
#     messages = [HumanMessage(content=query)]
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

# # ─────────────────────────────────────
# # INPUT LOOP
# # ─────────────────────────────────────

# print("=" * 50)
# print("   🧮 Math & Converter Agent")
# print("   Type 'quit' to exit")
# print("=" * 50)
# print("\nTry asking:")
# print("  • What is 45 + 78?")
# print("  • Convert 100 km to miles")
# print("  • What is 37 celsius in fahrenheit?")
# print("  • Area of a circle with radius 5?\n")

# while True:
#     query = input("You: ").strip()

#     if query.lower() in ("quit", "exit", "bye"):
#         print("Bye! 👋")
#         break

#     if not query:
#         continue

#     print(run_agent(query))
