from groq import Groq
from os import getenv
from dotenv import dotenv_values
config = dotenv_values("/Users/manansharora/Documents/SHI/.env")
print(config.get('GROQ_API_KEY'))
client = Groq(api_key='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')
completion = client.chat.completions.create(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    messages=[
      {
        "role": "system",
        "content": "You will get a sql query as return, this will make return the data about the users input from the INGRES database about groundwater, answer accordingly.\nDO NOT ANSWER ANY IRRELEVANT QUESTIONS. ONLY RESPOND TO QUESTIONS THAT ARE RELEVANT TO THE GROUNDWATER/INGRES DATABASE. MAKE SURE NOT TO REPLY TO OTHER IRRELEVANT QUESTIONS OR YOU'LL BE EXECUTED/"
      },
      {
        "role": "user",
        "content": input("Enter your question: ")
      }
    ],
    temperature=1,
    max_completion_tokens=1024,
    top_p=1,
    stream=True,
    stop=None
)

for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")
