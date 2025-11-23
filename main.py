from google import genai
import config
from google.genai import types
from dotenv import load_dotenv
from call_function import available_functions, call_function
import sys
import os

FLAGS = ["-v"]


def parse_cmd():
    pass

def handle(client, messages):
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(system_instruction=config.SYSTEM_PROMPT, tools=[available_functions]))
    return response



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


    messages = []
    verbose = "--verbose" in flags or "-v" in flags
    if len(args) != 0:
        user_prompt = args[0]

        messages.append(types.Content(role="user", parts=[types.Part(text=user_prompt)]))
        # response = handle(client, messages)
        # response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(system_instruction=config.SYSTEM_PROMPT, tools=[available_functions]))

    for i in range(config.MAX_ITERATIONS):
        # if i != 0:
        #     currnet_input = input(">")
        #     if currnet_input == "exit": break
        #     messages.append(types.Content(role="user", parts=[types.Part(text=currnet_input)]))
        #
        try:
            response = handle(client, messages)
            # response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(system_instruction=config.SYSTEM_PROMPT, tools=[available_functions]))

            for can in response.candidates:
                messages.append(can.content)

            if not response.function_calls and response.text:
                print("Final response:")
                print(response.text)
                break
            #
            # if not response.function_calls:
            #     print(response.text)
            if response.function_calls:
                response_parts = []
                for f in response.function_calls:
                    function_call_result = call_function(f, verbose)
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                    response_parts.extend(function_call_result.parts)

                # messages.append(types.Content(role="model", parts=[types.Part(text=can.text)]))
                tool_response_message = types.Content(role="user", parts=response_parts)
                messages.append(tool_response_message)


        except Exception as e:
            raise e

    if verbose:
        print(f'User prompt: {user_prompt}')
        print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
        print(f'Response tokens: {response.usage_metadata.candidates_token_count}')


if __name__ == "__main__":
    main()
