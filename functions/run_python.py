import subprocess
import os
import functools
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute the specified Python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to execute files from, relative to the working directory. If not provided, executes files in the working directory itself.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    if file_path.startswith(("/", ".")):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(file_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        if args == []:
            completed_process = subprocess.run(["python", os.path.abspath(os.path.join(working_directory, file_path))], timeout=30, capture_output=True, text=False)
            strout = f'STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}'
        else:
            for item in args:
                completed_process = subprocess.run(["python", os.path.abspath(os.path.join(working_directory, file_path)), item], timeout=30, input=item, capture_output=True, text=True)
                strout = f'STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}'
        if completed_process is None:
            return 'No output produced.'
        if completed_process.returncode != 0:
            strout += f'\n"Process exited with code {completed_process.returncode}"'
        return strout
    except subprocess.CalledProcessError as e:
        return f"Error: executing Python file: {e}"