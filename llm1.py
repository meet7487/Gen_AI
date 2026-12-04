from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client=OpenAI()
# initialize the client

def get_ai_response(user_prompt):
   response=client.chat.completions.create(
         model="get-3.5-turbo",
         message=[
            {"role":""}
            {"role":"user","content":user_prompt}
         ]

    )
   return response.choice[0].message.content

#  example useage:--

prompt="Explian Why the sky is blue like I'm five years old"
print(get_ai_response(prompt))