from google import genai
from google.genai import types
from get_files_info import get_files_info
from get_file_content import get_file_content
from write_file import write_file
from run_python import run_python_file

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    function_call_part.args["working_directory"] = "./calculator"
    function_name = function_call_part.name
    match function_name:
        case "get_files_info":
            function_result = get_files_info(**function_call_part.args)
        case "get_file_content":
            function_result = get_file_content(**function_call_part.args)
        case "write_file":
            function_result = write_file(**function_call_part.args)
        case "run_python_file":
            function_result = run_python_file(**function_call_part.args)
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"error": f"Unknown function: {function_name}"},
                    )
                ],
            )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )