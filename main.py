import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

if len(sys.argv) == 0:
     sys.exit(1)
user_prompt = sys.argv[1]
messages = [
     types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)
system_prompt = system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan but do not write text until you have the final answer. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

The working directory is the calculator directory.
"""
try:
     n = 0
     while n < 5:
          n += 1
          response = client.models.generate_content(
          model='gemini-2.0-flash-001',
          contents=messages,
          config=types.GenerateContentConfig(
               tools=[available_functions],
               system_instruction=system_prompt
          )
          )
          for candidate in response.candidates:
               messages.append(candidate.content)
               print(messages)
          if response.function_calls is not None:
               for fun in response.function_calls:
                    print(f"Calling function: {fun.name}({fun.args})")
                    if (not len(sys.argv) > 2) or (not sys.argv[2] == "--verbose"):
                         #if sys.argv[2] == "--verbose":
                         function_call_result = call_function(fun)
                    else:
                         function_call_result = call_function(fun, sys.argv[2])
                    if not function_call_result.parts[0].function_response.response:
                         raise Exception("Invalid Function Call")
                    messages.append(types.Content(role="user", parts=function_call_result.parts)) # <--- Where errors might occur.

          prompt_tokens = response.usage_metadata.prompt_token_count
          resp_tokens = response.usage_metadata.candidates_token_count
          if len(sys.argv) > 2:
               if sys.argv[2] == "--verbose":
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                    print(f"User prompt: {user_prompt}")
                    print(f"Prompt tokens: {prompt_tokens}")
                    print(f"Response tokens: {resp_tokens}")
          if response.text:
               print(response.text)
               # break
except:
     raise Exception("Agent Execution Failure")
