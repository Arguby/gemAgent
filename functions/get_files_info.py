import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    new_path = os.path.join(working_directory, directory)
    if not os.path.abspath(new_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(new_path):
        return f'Error: "{directory}" is not a directory'
    try:
        listed_dir = os.listdir(new_path)
    except:
        return "Error: Empty directory"
    def con_fun(content):
        try:
            test_path = os.path.join(new_path, content)
            file_size = os.path.getsize(test_path)
            is_dir = os.path.isdir(test_path)
        except:
            return "Error: Contents have invalid properties"
        return f"- {content}: file_size={file_size} bytes, is_dir={is_dir}"
    current_str = "\n".join(list(map(con_fun, listed_dir)))
    return current_str