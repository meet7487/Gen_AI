from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

class QuestionPaperRequest(BaseModel):
    topic: str
    marks: int
    questiontype: str
    marksPerQuestion: int

@app.post("/generate-question-paper")
async def generate_question_paper(data: QuestionPaperRequest):

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a question paper generator and give me output in String Formate"),
        ("user", "Create a question paper on {topic} of total marks {marks}, question type {questiontype}, with {marksPerQuestion} marks per question.")
    ])

    parsher=StrOutputParser()

    chain = prompt | client | parsher

    response = chain.invoke({
        "topic": data.topic,
        "marks": data.marks,
        "questiontype": data.questiontype,
        "marksPerQuestion": data.marksPerQuestion
    })
    print(response)

    return {
        "topic": data.topic,
        "questiontype": data.questiontype,
        "questionPaper": response
    }





















