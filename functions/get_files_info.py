import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(full_path, directory))
        if os.path.commonpath([full_path, target_dir]) != full_path:
            return f'  Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'  Error: "{directory}" is not a directory'

        results = []

        for filename in os.listdir(target_dir):
            item_path = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(item_path)
            file_size = os.path.getsize(item_path)
            results.append( f"  - {filename}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(results)
    except Exception as e:
        return f"  Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
