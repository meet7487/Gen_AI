# pip install langchain
# pip install langchain-core
# pip install langchain-openai

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Create LLM model
llm = ChatOpenAI(
    model="gpt-5.5",
    temperature=0.9,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Prompt Template
QuestionPromptTemplate = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"),
    ("user", "Create a question paper on topic {topic}, of marks {marks} and difficulty level {difficulty}")
])

# Create chain
chain = QuestionPromptTemplate | llm 

# Invoke chain
response = chain.invoke({
    "topic": "Python Programming",
    "marks": 100,
    "difficulty": "Medium",
})

# Print response
print(response.content)

