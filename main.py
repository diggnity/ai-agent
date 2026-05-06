import os
import sys
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()

MAX_ITERS = 20


def main():
    parser = argparse.ArgumentParser(description="A simple CLI tool to query the Gemini API.")
    parser.add_argument("user_prompt", type=str, help="The prompt you want to send to the model.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("API key not found")
        return

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    for i in range(MAX_ITERS):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )

        if response.usage_metadata is None:
            raise RuntimeError("Failed API request")

        if args.verbose:
            print(f"--- iteration {i} ---")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if not response.function_calls:
            print("Response:")
            print(response.text)
            return

        function_responses = []
        for fc in response.function_calls:
            result_content = call_function(fc, verbose=args.verbose)
            if not result_content.parts or not result_content.parts[0].function_response:
                raise RuntimeError("empty function response")
            if args.verbose:
                print(f"-> {result_content.parts[0].function_response.response}")
            function_responses.extend(result_content.parts)

        if not function_responses:
            raise RuntimeError("no function responses generated")
        messages.append(types.Content(role="user", parts=function_responses))

    print(f"Hit max iterations ({MAX_ITERS}) without final response.")
    sys.exit(1)


if __name__ == "__main__":
    main()
