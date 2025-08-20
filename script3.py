import os
from openai import OpenAI

# Get API key from environment variable for security
# To use: export OPENAI_API_KEY="your-api-key-here"
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", ""))

response = client.chat.completions.create(
  model="gpt-4o",  # You can use 'gpt-4o', 'gpt-4-turbo', or 'gpt-3.5-turbo'
  messages=[
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Write a short motivational quote."}
  ]
)

print(response.choices[0].message)


