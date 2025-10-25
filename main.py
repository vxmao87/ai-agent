import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import call_function, available_functions
from prompts import system_prompt


# Main prompt: "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
# Format to follow: uv run main,py "<prompt>" (--verbose)
def main():
    print("Hello from ai-agent!")
    load_dotenv()

    verbose = "--verbose" in sys.argv or "-v" in sys.argv

    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    if not args:
        print("Please provide your prompt response in the command line!")
        sys.exit(1)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    generate_content(client, messages, verbose)


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        return response.text
    
    for function_call_part in response.function_calls:
        # print(f"Calling function: {function_call_part.name}({function_call_part.args})")
        function_call_result = call_function(function_call_part, verbose)
        function_call_result_part = function_call_result.parts[0].function_response.response
        if not function_call_result_part:
            raise Exception("No response data given.")
        
        if verbose:
            print(f"-> {function_call_result_part}")
    



if __name__ == "__main__":
    main()
