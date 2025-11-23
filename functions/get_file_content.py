import os
from google.genai import types
from config import MAX_SIZE


def get_file_content(working_directory, file_path):
    full_path = os.path.abspath(os.path.join(working_directory, file_path))
    abs_working_dir = os.path.abspath(working_directory)
    MAX_MESSAGE = f"[...File '{file_path}' truncated at 10000 characters]"

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        return f'Error: "{file_path}" is not a file'

    try:
        content = ""
        
        with open(full_path, "r") as file:
            content = file.read(MAX_SIZE)

        if os.path.getsize(full_path) > 10000:
            content += MAX_MESSAGE

        return content
    except Exception as e:
        return f"Error: reading file '{file_path}': {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists the given file path file content , constrained to the working directory, with maximum read of 10000 characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory. If not provided it returns an error.",
            ),
        },
        required=["file_path"],
    ),
)
