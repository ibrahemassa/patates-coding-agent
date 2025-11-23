from google.genai import types
import os

def write_file(working_directory, file_path, content):
    full_path = os.path.abspath(os.path.join(working_directory, file_path))
    abs_working_dir = os.path.abspath(working_directory)

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_path):
        try:
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
        except Exception as e:
            return f"Error: creating directory: {e}"
    if os.path.exists(full_path) and os.path.isdir(full_path):
        return f'Error: "{file_path}" is a directory, not a file'

    try:
        with open(full_path, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: writing to {file_path}: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the given content to the given file path and overwrite the current content if any, constrained to the working directory, if the file doesnt exist it creates it.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory. If not provided it returns an error.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written in the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
