import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    if api_key is None:
        raise RuntimeError("No Openrouter API KEY found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    messages = [
        {
            "role": "user",
            "content": args.user_prompt
        }
    ]

    response = client.chat.completions.create(
        model = "openrouter/free",
        messages = messages,
    )

    usage = response.usage
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        if usage is not None:
            print(f"Prompt tokens: {usage.prompt_tokens}")
            print(f"Response tokens: {usage.completion_tokens}")

    print("Response:")
    print(response.choices[0].message.content)




if __name__ == "__main__":
    main()
