import os
import sys
sys.path.append('/home/mecha/workspace/github.com/mecha/agent/functions')
import config
from google import genai
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to read the files from, relative to the working directory. If not provided, reads files in the working directory itself.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    new_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(new_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(new_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    with open(new_path, "r") as f:
        try:
            if os.path.getsize(new_path) > config.max_chars:
                file_content_string = f.read(config.max_chars)
                file_content_string += '[...File "{file_path}" truncated at 10000 characters]'
            else:
                file_content_string = f.read()
            return file_content_string
        except:
            return "Error: config.py does not contain a valid value for max_chars"
        
        