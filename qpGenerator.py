# from fastapi import FastAPI
# from pydantic import BaseModel
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser
# import os

# load_dotenv()


# app = FastAPI()

# # ---------------- OPENAI ----------------

# llm = ChatOpenAI(
#     model="gpt-3.5-turbo",
#     api_key=os.getenv("OPENAI_API_KEY")
# )

# # ---------------- MODEL ----------------

# class QuestionPaperBody(BaseModel):
#     topic: str
#     totalMarks: int
#     questionType: str
#     marksPerQuestion: int

# class Question(BaseModel):
#     Question : str
#     Options : list[str]
#     answer : str

# class QuestionPaper(BaseModel):
#     topic : str
#     passing_marks : int
#     questions : list[Question]

# # ---------------- API ----------------
# parser = PydanticOutputParser(pydantic_object=QuestionPaper)

# @app.post("/questionpaperGenerator")
# async def generate_question_paper(data: QuestionPaperBody):

#     prompt = ChatPromptTemplate.from_messages([
#         ("system", "You are a question paper generator. {format}."),
#         ("user", "Generate a question paper with {questionType} questions on {topic} for {totalMarks} marks.")
#     ])

#     chain = prompt | llm | parser

#     response = chain.invoke({
#         "topic" : data.topic,
#         "totalMarks" : data.totalMarks,
#         "questionType" : data.questionType,
#         "format" : parser.get_format_instructions()
#     })

#     # STRING FORMAT IN TERMINAL
#     print("\n========== QUESTION PAPER ==========\n")
#     print(response)

#     # JSON FORMAT
#     return {
#         "topic": data.topic,
#         "questionType": data.questionType,
#         "questionPaper": response
#     }













from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

import string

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
        ("system", "You are a question paper generator."),
        ("user", "Create a question paper on {topic} of total marks {marks}, question type {questiontype}, with {marksPerQuestion} marks per question.")
    ])

    chain = prompt | client

    response = chain.invoke({
        "topic": data.topic,
        "marks": data.marks,
        "questiontype": data.questiontype,
        "marksPerQuestion": data.marksPerQuestion
    })
    print( response.content)

    return {
        "topic": data.topic,
        "questiontype": data.questiontype,
        "questionPaper": response.content
    }




























# # from fastapi import FastAPI
# # from pydantic import BaseModel
# # from langchain_openai import ChatOpenAI
# # from dotenv import load_dotenv
# # import os

# # load_dotenv()

# # app = FastAPI()

# # question_papers = []

# # llm = ChatOpenAI(
# #     model="gpt-3.5-turbo",
# #     api_key=os.getenv("OPENAI_API_KEY")
# # )

# # class QuestionPaper(BaseModel):
# #     topic: str
# #     totalMarks: int
# #     questionType: str
# #     marksPerQuestion: int

# # @app.post("/questionpaperGenerator")
# # async def generate_question_paper(data: QuestionPaper):

# #     prompt = f"""
# #     Generate {data.questionType} questions on {data.topic}
# #     for {data.totalMarks} marks.
# #     """

# #     response = llm.invoke(prompt)

# #     paper = {
# #         "id": len(question_papers) + 1,
# #         "topic": data.topic,
# #         "questionType": data.questionType,
# #         "questionPaper": response.content
# #     }

# #     question_papers.append(paper)

# #     # Return only latest paper
# #     return paper


# # @app.get("/questionpapers")
# # async def get_all_papers():

# #     return question_papers