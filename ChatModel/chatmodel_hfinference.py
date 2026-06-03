import os
from huggingface_hub import InferenceClient

# 1. Make sure your fine-grained token is explicitly set
os.environ["HF_TOKEN"] = ""

# 2. Initialize the client using the environment variable
client = InferenceClient(
    api_key=os.environ["HF_TOKEN"],
)

# 3. Use an officially supported free serverless model ID (No suffixes like :provider)
completion = client.chat.completions.create(
    model="Qwen/Qwen2.5-7B-Instruct", 
    messages=[
        {
            "role": "user",
            "content": "Kylian Mbappe?"
        }
    ],
    max_tokens=500
)

# 4. Print just the clean text response
print(completion.choices[0].message.content)