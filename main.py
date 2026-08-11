import os
import argparse

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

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
        "role": "system",
        "content": system_prompt,
    },
    {   
        "role": "user",
        "content": args.user_prompt,
    },
    
]

for _ in range(20):

    response = client.chat.completions.create(
        model='openrouter/free',
        messages=messages,
        tools=available_functions,
        temperature=0,
    )

    if response is None:
        raise RuntimeError("Response was None. The API request may have failed.")

    message = response.choices[0].message
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)
            if not result_message["content"]:
                raise RuntimeError(f"Fatal error calling function {tool_call.function.name}")
            messages.append(result_message)
            if args.verbose:
                print(f"-> {result_message['content']}")
    else:
        print(f"-> {message.content}")
        break
