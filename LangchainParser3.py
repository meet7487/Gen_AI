from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

parser = StrOutputParser()    

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert educator. Give output as a string."),
    ("user", "Create a question paper on {topic}, {marks} marks, {difficulty}."),
])

# Chain: prompt → llm → parser
chain = prompt | llm | parser
response = chain.invoke({
    "topic": "Python programming",
    "marks": 100,
    "difficulty": "medium"
})
print(response)   # plain text string (not AIMessage object)




# from langchain_openai import ChatOpenAI  # Changed this line
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv

# load_dotenv()

# llm = ChatOpenAI(model="gpt-3.5-turbo")

# QuestionPromptTemplate = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful assistant. Give output in string format only."),
#     ("user", "Create a question paper on topic {topic}, of marks {marks} and difficulty level {difficulty}."),
# ])

# parser = StrOutputParser()

# chain = QuestionPromptTemplate | llm | parser

# response = chain.invoke({"topic": "Python programming", "marks": 100, "difficulty": "medium"})

# print(response)