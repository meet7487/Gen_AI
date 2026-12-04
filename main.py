

import json 
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
print(os.getenv("NAME"))
client=OpenAI()

messages=[
    {"role":"system","content":"you are a world travel guide and u need to answer questions about travel and tourism. You will provide detailed information about popular tourist destinations, local culture, and travel tips. You will also recommend activities and attractions for travelers to explore. Your responses should be informative, engaging, and helpful for travelers planning their trips. "},
]

for i in range(1,5,1):
    user_input=input("User: ")
    messages.append({"role":"user", "content": user_input})
    response=client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=messages,
        temperature=0.9
    )

    messages.append({"role":"assistant", "content": response.choices[0].message.content})
    print(response.choices[0].message.content)