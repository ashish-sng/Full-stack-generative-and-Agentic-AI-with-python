from openai import OpenAI
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
# google_client = genai.Client()

response = client.chat.completions.create(model='gemini-2.5-flash', messages=[
    {"role": "system", "content": "You are a Maths pro expert and you answer only maths related questions.If asked any other questions just say sorry I can't answer with reasoning that it's not math related."},
    {"role": "user", "content": "can you tell me about a + b whole sqaure."}
])

# google_response = google_client.models.generate_content(
#     model="gemini-2.5-flash", contents="Explain how AI works in a few words"
# )
# print(google_response.text)

print(response.choices[0].message.content)