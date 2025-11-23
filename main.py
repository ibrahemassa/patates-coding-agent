from google import genai
import config
from google.genai import types
from dotenv import load_dotenv
from call_function import available_functions
import sys
import os

FLAGS = ["-v"]


def parse_cmd():
    pass


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    args = []
    flags = []
    for i in sys.argv[1:]:
        if "-" in i and " " not in i:
            flags.append(i)
        else:
            args.append(i)

    if len(args) == 0:
        print("You need to pass a prompt!")
        sys.exit(1)


    verbose = "--verbose" in flags or "-v" in flags
    user_prompt = args[0]

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(system_instruction=config.SYSTEM_PROMPT, tools=[available_functions]))

    for f in response.function_calls:
        print(f"Calling function: {f.name}({f.args})")
    if not response.function_calls:
        print(response.text)

    if verbose:
        print(f'User prompt: {user_prompt}')
        print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
        print(f'Response tokens: {response.usage_metadata.candidates_token_count}')


if __name__ == "__main__":
    main()
