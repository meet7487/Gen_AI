from langchain_openai import ChatOpenAI  # Changed this line
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv 
import json

load_dotenv()

llm = ChatOpenAI(model="gpt-3.5-turbo")

QuestionPromptTemplate = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Give output in JSON format only."),
    ("user", "Create a question paper on topic {topic}, of marks {marks} and difficulty level {difficulty}."),
])

parser = JsonOutputParser()

chain = QuestionPromptTemplate | llm | parser

response = chain.invoke({"topic": "Python programming", "marks": 100, "difficulty": "medium","format_instructions":parser.get_format_instructions()})

print(json.dumps(response, indent=4))