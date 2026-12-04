from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI()

sys_Prompt=input("Enter System Prompt :")
message = [
    {
        "role": "system",
        # "content": "You are a helpful assistant."
        "content": sys_Prompt
    }
]
for i in range(3):
    user_input = input("User: ")
    message.append({
        "role": "user",
        "content": user_input
    })
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=message,
        temperature=0,
        max_tokens=100,
        top_p=0.9

    )
    
    assistant_response = response.choices[0].message.content
    print("Assistant:", assistant_response)
    message.append({
        "role": "assistant",
        "content": assistant_response
    })

    