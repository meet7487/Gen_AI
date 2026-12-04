import requests
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()


# Weather Tool
@tool
def get_weather(city: str) -> str:
    """Get the current weather of a city."""

    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        return f"Unable to fetch weather for {city}: {exc}"

    temp = data["current_condition"][0]["temp_C"]
    condition = data["current_condition"][0]["weatherDesc"][0]["value"]

    return f"The current temperature in {city} is {temp} C and the weather is {condition}."


# Sum Tool
@tool
def sum_numbers(a: int, b: int) -> str:
    """Add two numbers and return the result."""

    result = a + b
    return f"The sum of {a} and {b} is {result}."


# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Bind Tools
tools = [get_weather, sum_numbers]
tool_registry = {tool.name: tool for tool in tools}
llm_with_tools = llm.bind_tools(tools)


def run_agent(query: str) -> str:
    messages = [HumanMessage(content=query)]
    response = llm_with_tools.invoke(messages)
    messages.append(response)

    if not response.tool_calls:
        return response.content

    for tool_call in response.tool_calls:
        selected_tool = tool_registry[tool_call["name"]]
        tool_result = selected_tool.invoke(tool_call["args"])
        messages.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"],
            )
        )

    final_response = llm_with_tools.invoke(messages)
    return final_response.content


for i in range(3):
    query = input("\nEnter your query: ")

    print("\nFinal Answer:")
    print(run_agent(query))
















# import json
# import requests
# from dotenv import load_dotenv

# from langchain.tools import tool
# from langchain_openai import ChatOpenAI

# load_dotenv()


# @tool
# def get_weather(city: str) -> str:
#     """Get the current weather of a city."""
#     url = f"https://wttr.in/{city}?format=j1"
#     response = requests.get(url)
#     data = response.json()
#     temp = data["current_condition"][0]["temp_C"]
#     condition = data["current_condition"][0]["weatherDesc"][0]["value"]
#     return f"The current temperature in {city} is {temp}°C and the weather is {condition}."


# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0
# )

# llm_with_tools = llm.bind_tools([get_weather])


# for i in range(3):
#     query = input("\nEnter your query: ")
#     response = llm_with_tools.invoke(query)

#     print("\n========== Response ==========")
#     print(json.dumps(response.model_dump(), indent=4, default=str))

#     if response.tool_calls:
#         for tool_call in response.tool_calls:
#             tool_name = tool_call["name"]
#             tool_args = tool_call["args"]
#             print("\nTool Name :", tool_name)
#             print("Tool Args :", tool_args)
#             # if tool_name == "get_weather":
#             #     result = get_weather.invoke(tool_args)
#             #     print("\nTool Output:")
#             #     print(result)
#     else:
#         print("\nAssistant:")
#         print(response.content)































# import os
# import json
# import requests
# from dotenv import load_dotenv
# from langchain.tools import tool
# from langchain_openai import ChatOpenAI

# # Load environment variables
# load_dotenv()


# # Weather Tool
# @tool
# def get_weather(city: str) -> str:
#     """
#     Get current weather, AQI, humidity, visibility, and wind speed for a city.
#     """

#     api_key = os.getenv("WEATHER_API_KEY")

#     url = (
#         f"http://api.weatherapi.com/v1/current.json"
#         f"?key={api_key}&q={city}&aqi=yes"
#     )

#     response = requests.get(url)

#     if response.status_code != 200:
#         return f"Error: Unable to fetch weather data for {city}"

#     data = response.json()

#     current = data["current"]

#     temp = current["temp_c"]
#     humidity = current["humidity"]
#     visibility = current["vis_km"]
#     wind_speed = current["wind_kph"]
#     condition = current["condition"]["text"]

#     # AQI Information
#     aqi = current["air_quality"]["us-epa-index"]

#     aqi_status = {
#         1: "Good",
#         2: "Moderate",
#         3: "Unhealthy for Sensitive Groups",
#         4: "Unhealthy",
#         5: "Very Unhealthy",
#         6: "Hazardous"
#     }.get(aqi, "Unknown")

#     return f"""
# Weather Report for {city}

# 🌡 Temperature : {temp}°C
# ☁ Condition   : {condition}
# 💧 Humidity    : {humidity}%
# 👁 Visibility  : {visibility} km
# 🌬 Wind Speed  : {wind_speed} km/h

# 🏭 AQI Index   : {aqi}
# 📊 AQI Status  : {aqi_status}
# """


# # Sum Tool
# @tool
# def sum_numbers(a: int, b: int) -> str:
#     """
#     Add two numbers and return the result.
#     """

#     result = a + b
#     return f"The sum of {a} and {b} is {result}."


# # Initialize LLM
# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0
# )

# # Bind tools
# llm_with_tools = llm.bind_tools([
#     get_weather,
#     sum_numbers
# ])


# # Chat Loop
# while True:

#     query = input("\nEnter your query (type 'exit' to quit): ")

#     if query.lower() == "exit":
#         print("Goodbye!")
#         break

#     response = llm_with_tools.invoke(query)

#     print("\n==============================")
#     print("LLM Response Object")
#     print("==============================")

#     try:
#         print(json.dumps(response.dict(), indent=4, default=str))
#     except:
#         print(response)

#     # Tool Calling
#     if response.tool_calls:

#         for tool_call in response.tool_calls:

#             tool_name = tool_call["name"]
#             tool_args = tool_call["args"]

#             print("\n------------------------------")
#             print("Tool Name :", tool_name)
#             print("Tool Args :", tool_args)
#             print("------------------------------")

#             if tool_name == "get_weather":
#                 result = get_weather.invoke(tool_args)
#                 print("\nTool Result:")
#                 print(result)

#             elif tool_name == "sum_numbers":
#                 result = sum_numbers.invoke(tool_args)
#                 print("\nTool Result:")
#                 print(result)

#     else:
#         print("\nFinal Answer:")
#         print(response.content)
