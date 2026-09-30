import os, argparse
from dotenv import load_dotenv


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

from openai import OpenAI

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key = api_key
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [{"role": "user", "content": args.user_prompt},]

response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
)

def main():
    print("Hello from ai-agent!")

    if response.usage is None:
        raise RuntimeError("No connection to the API")
    x = response.usage.prompt_tokens
    y = response.usage.completion_tokens

    if args.verbose is True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {x}\nResponse tokens: {y}")

    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
