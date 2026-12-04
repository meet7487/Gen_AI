# import math
# from dotenv import load_dotenv

# from langchain_core.tools import tool
# from langchain_core.messages import HumanMessage, ToolMessage
# from langchain_openai import ChatOpenAI

# load_dotenv()

# # =====================================================
# # TOOLS
# # =====================================================

# @tool
# def add(a: float, b: float) -> float:
#     """Adds two numbers together."""
#     return a + b


# @tool
# def multiply(a: float, b: float) -> float:
#     """Multiplies two numbers together."""
#     return a * b


# @tool
# def celsius_to_f(celsius: float) ->float:
#     """Converts Celsius to Fahrenheit."""
#     return (celsius * 9 / 5) + 32


# @tool
# def km_to_miles(km: float) -> float:
#     """Converts kilometres to miles."""
#     return round(km * 0.621371, 4)


# @tool
# def circle_area(radius: float) -> float:
#     """Calculates the area of a circle."""
#     return round(math.pi * radius * radius, 4)


# tools = [
#     add,
#     multiply,
#     celsius_to_f,
#     km_to_miles,
#     circle_area,
# ]

# tool_map = {tool.name: tool for tool in tools}

# # =====================================================
# # LLM
# # =====================================================

# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0,
# )

# llm_with_tools = llm.bind_tools(tools)

# # =====================================================
# # AGENT
# # =====================================================

# def run_agent(query: str):

#     print("\n" + "═" * 60)
#     print(f"QUERY : {query}")
#     print("─" * 60)

#     messages = [
#         HumanMessage(content=query)
#     ]

#     while True:

#         response = llm_with_tools.invoke(messages)

#         # No tool required
#         if not response.tool_calls:
#             print("\n✅ Final Answer:")
#             print(response.content)
#             break

#         print("\n🔧 Tools requested:")

#         messages.append(response)

#         for tool_call in response.tool_calls:

#             tool_name = tool_call["name"]
#             tool_args = tool_call["args"]
#             tool_id = tool_call["id"]

#             result = tool_map[tool_name].invoke(tool_args)

#             print(f"   {tool_name}({tool_args}) -> {result}")

#             messages.append(
#                 ToolMessage(
#                     content=str(result),
#                     tool_call_id=tool_id,
#                     name=tool_name,
#                 )
#             )


# # =====================================================
# # TEST
# # =====================================================

# queries = [
#     "What is the area of a circle with radius 7?",
#     "Convert 100 km to miles and multiply the answer by 3.",
#     "37 Celsius to Fahrenheit, then add 5.",
# ]

# for q in queries:
#     run_agent(q)









import math
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_openai import ChatOpenAI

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

# Map tool name → tool function so we can call the right one
tool_map = {t.name: t for t in tools}

# ─────────────────────────────────────
# LLM + BIND TOOLS
# ─────────────────────────────────────

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
llm_with_tools = llm.bind_tools(tools)

# ─────────────────────────────────────
# AGENT LOOP  (bind_tools pattern)
# ─────────────────────────────────────

def run_agent(query: str):
    print(f"\n{'═'*55}")
    print(f"QUERY: {query}")
    print('─'*55)

    # Step 1: first LLM call — may return tool_calls
    messages = [HumanMessage(content=query)]
    response = llm_with_tools.invoke(messages)

    # Step 2: keep looping until LLM stops asking for tools
    while response.tool_calls:
        print(f"🔧 Tools requested: {[tc['name'] for tc in response.tool_calls]}")

        # Step 3: run every tool the LLM requested
        tool_results = []
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            result = tool_map[tool_name].invoke(tool_args)
            print(f"   {tool_name}({tool_args}) → {result}")

            # Wrap result in ToolMessage so LLM can read it
            tool_results.append(
                ToolMessage(content=str(result))
            )

        # Step 4: send tool results back to LLM
        messages = messages + [response] + tool_results
        response = llm_with_tools.invoke(messages)

    # Step 5: LLM has no more tool_calls → final answer
    print(f"\n✅ Final Answer: {response.content}")


# ─────────────────────────────────────
# TEST QUERIES
# ─────────────────────────────────────

queries = [
    "What is the area of a circle with radius 7?",
    "Convert 100 km to miles, then multiply that result by 3.",
    "It is 37 degrees Celsius. What is that in Fahrenheit? Then add 5 to it.",
]

for q in queries:
    run_agent(q)