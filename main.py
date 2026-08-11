import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

load_dotenv()

parser = argparse.ArgumentParser(description='Chatbot')
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action='store_true', help='Enable verbose output')
args = parser.parse_args()

api_key = os.environ.get('OPENROUTER_API_KEY')

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages = [
    {
        "role": "user",
        "content": args.user_prompt,
    }
]

response = client.chat.completions.create(
    model='openrouter/free',
    messages=messages,
)

if response is None:
    raise RuntimeError("Response was None. The API request may have failed.")

if args.verbose:
    print(f"User prompt: {messages[0]['content']}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")

print(response.choices[0].message.content)
