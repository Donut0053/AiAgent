import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(os.path.abspath(working_directory), file_path))

        if os.path.commonpath([abs_working_dir, full_path]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'

schema_write_file  = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites the contents of a file in the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
           "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
           "content": types.Schema(
               type=types.Type.STRING,
               description="Text content to write to the file",
            ),
        },
        required = ["file_path","content"],
    ),
)
