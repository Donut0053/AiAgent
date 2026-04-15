import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_functions import available_functions, call_function
import sys

def main():

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("no API key")

    client = genai.Client(api_key=api_key)

    for _ in range(20):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt)
        )

        if not response.usage_metadata:
            raise RuntimeError("Gemini API response appears to be malformed")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        for candidate in response.candidates:
            messages.append(candidate.content)

        if response.function_calls:
            function_results = []
            for function_call in response.function_calls:
                call_result=call_function(function_call, verbose=args.verbose)
                if not call_result.parts:
                    raise ValueError(".parts is empty")
                if not call_result.parts[0].function_response:
                    raise ValueError("Function response is None")
                if not call_result.parts[0].function_response.response:
                    raise ValueError("Response is None")
                function_results.append(call_result.parts[0])
                if args.verbose:
                    print(f"-> {call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            return

    print("Max iterations were reached")
    sys.exit(1)

if __name__ == "__main__":
    main()
