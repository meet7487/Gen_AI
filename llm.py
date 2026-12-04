from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
  
client = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY')
)

response = client.responses.create(
    model="gpt-3.5-turbo",
    instructions="Act as my Python Instructor",
    input="Expian me Function with example",
)

print(response.output_text)