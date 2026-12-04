# CHUNK FOR LOOP :--
# LangChain LLM Streaming Example

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

# Initialize the ChatOpenAI model
llm = ChatOpenAI(model="gpt-5.5", temperature=0.7)

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "Act as {speciality} instructor."),
    # ("assistant", "I will explain the topic in a simple and beginner-friendly way with examples."),
    ("user", "Explain the concept of {topic}.")
])

# Create a chain
chain = prompt_template | llm

# Take input from user
speciality = input("Enter speciality: ")
topic = input("Enter topic: ")

# Stream the response
response = chain.stream({
    "speciality": speciality,
    "topic": topic
})

# Print each chunk as it arrives
for chunk in response:
    print(chunk.content,end="")

print("\n**********End of streaming response**********")
