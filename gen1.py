from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

# api_key = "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"

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
response = client.responses.create(
    model="gpt-3.5-turbo",
    instructions="Act as my helpful assistant",
    input="What is capital of france ",
)
print(response.output_text)



