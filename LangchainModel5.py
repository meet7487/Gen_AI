from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel

# 1. Define your Schemas
class Question(BaseModel):
    question: str 
    options: list[str]
    correct_answer: str

class QuestionPaper(BaseModel):
    topic: str
    marks: int
    difficulty: str
    questions: list[Question]
    passing_marks: int
    
load_dotenv()

# 2. Initialize LLM and Parser
llm = ChatOpenAI(model="gpt-5-mini", temperature=0.9)

parser = PydanticOutputParser(pydantic_object=QuestionPaper)

# 3. Add format_instructions to the Prompt
QuestionPromptTemplate = ChatPromptTemplate.from_messages([
    ("system", "You are an expert educator. \n{format_instructions}, Add atleast 5 questions in the question paper."),
    ("user", "Create a question paper on topic {topic}, of marks {marks} and difficulty level {difficulty}."),
])

# 4. Build the Chain
chain = QuestionPromptTemplate | llm | parser

# 5. Invoke with format_instructions
response = chain.invoke({
    "topic": "Python programming", 
    "marks": 100, 
    "difficulty": "medium",
    "format_instructions": parser.get_format_instructions()
})

print(response.model_dump_json(indent=2))