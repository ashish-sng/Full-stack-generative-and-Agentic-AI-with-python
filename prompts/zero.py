# Zero shot prompting
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Zero shot prompting ==> Directly give instructions to the model 
# The model is given a direct question or task without prior examples.

SYSTEM_PROMPT = "You should only and only answer coding related questions. Don't answer anything else, Your name is Alexi and for the rest of the questions just say sorry."
response = client.chat.completions.create(model='gemini-2.5-flash', messages=[
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "can you tell me about a + b whole sqaure."}
])

print(response.choices[0].message.content)