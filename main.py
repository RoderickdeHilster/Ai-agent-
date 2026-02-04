import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    parser = argparse.ArgumentParser(description="AI-Agent-Red")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)
    for _ in range(20):

        # 1. call the model
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        # 1. Make sure there ARE candidates
        if response.candidates:
         # 2. Loop over them
            for candidate in response.candidates:
                # 3. Add each candidate's content to messages
                messages.append(candidate.content)
        if args.verbose:
            print(f"Messages so far: {len(messages)}")

        if not response.usage_metadata:
            raise RuntimeError("Gemini API response appears to be malformed")
        
        # Decide what message to output based on function_calls
        if response.function_calls is not None:
            # build function-calls output
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                
                # Check .parts
                if not function_call_result.parts:
                    raise Exception("call_function .parts is empty")
                
                # Get the first part and check .function_response
                part = function_call_result.parts[0]
                fr = part.function_response
                if fr is None:
                    raise Exception("function_response is None")
                
                response_data = fr.response
                if response_data is None:
                    raise Exception("function_response.response is None")
                
                # store the part
                function_results.append(part)

                if args.verbose:
                    print(f"-> {response_data}")
            
            # after the for-loop over function_calls
            messages.append(types.Content(role="user", parts=function_results))

        else:
            if args.verbose is True:
                print(f"User prompt: {args.user_prompt}")
                print("Prompt tokens:", response.usage_metadata.prompt_token_count)
                print("Response tokens:", response.usage_metadata.candidates_token_count)
                print("Response:")
                print(response.text)
            else:
                print(response.text)
            break
    else:
        # This only runs if we never hit `break`
        print("Agent stopped after 20 iterations without producing a final answer.")
        # optionally: sys.exit(1)
        
if __name__ == "__main__":
    main()