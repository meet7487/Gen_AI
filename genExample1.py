from openai import OpenAI
api_key = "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"
client=OpenAI(api_key=api_key)
user_input=input("Enter your question: ") 
 
response=client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role":"system","content":"you are my Python assistant"},
        {"role":"user","content":user_input}
    ]
)
print(response.choices[0].message.content)













# from openai import OpenAI

# api_key = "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"

# client = OpenAI(
#     api_key=api_key
# )

# response = client.responses.create(
#     model="gpt-3.5-turbo",
#     instructions="Act as my helpful assistant",
#     input="What is capital of france ",
# )
# print(response.output_text)
