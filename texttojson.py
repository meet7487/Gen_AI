import json
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv 

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

parser = JsonOutputParser()

prompt = ChatPromptTemplate.from_template("""
Return ONLY valid JSON with:
- name (string)
- age (integer)
- skills (list of strings)
Text:
{input}
{format_instructions}""")

chain = prompt | llm | parser

input_text = "John is 25 years old and knows Python, AI, and Machine Learning"

result = chain.invoke({
    "input": input_text,
    "format_instructions": parser.get_format_instructions()
})

print(json.dumps(result, indent=4))