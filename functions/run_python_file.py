import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path= os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]

        if args:
            command.extend(args)

        completed_process= subprocess.run(command, cwd= abs_working_dir, capture_output= True, text= True, timeout= 30)

        string = ""

        X=completed_process.returncode

        if X != 0:
            string += f"Process exited with code {X}"

        if not completed_process.stdout and not completed_process.stderr:
            string += "No output produced"

        if completed_process.stdout:
            string += f"STDOUT: {completed_process.stdout}"

        if completed_process.stderr:
            string += f"STDERR: {completed_process.stderr}"

        return string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
           "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run",
            ),
           "args": types.Schema(
               type=types.Type.ARRAY,
               items=types.Schema(type=types.Type.STRING),
            ),
        },
        required = ["file_path"],
    ),
)
