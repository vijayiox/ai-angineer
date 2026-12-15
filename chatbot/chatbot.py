import os

import dotenv
from groq import Groq

dotenv.load_dotenv()

api_key = os.getenv("API_KEY")
model_name = os.getenv("MODEL_NAME")
provider = os.getenv("API_PROVIDER")

print(f"\nAPI Provider : {provider}")
print(f"Model Name : {model_name}\n")

client = Groq(api_key=api_key)

responses = client.chat.completions.create(
    model=model_name,
    messages=[{
        'role':'user',
        'content' : 'hi'
    }])

print(responses.choices[0].message.content)