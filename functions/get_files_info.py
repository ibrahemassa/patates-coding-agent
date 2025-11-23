from google.genai import types
import os

def get_files_info(working_directory, directory="."):
    full_path = os.path.abspath(os.path.join(working_directory, directory))
    abs_working_dir = os.path.abspath(working_directory)

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'

    try:
        files = os.listdir(full_path)
    except PermissionError:
        return f'Error: Permission denied accessing "{directory}"'

    result = []
    
    for file in files:
        name = file
        file_path = os.path.join(full_path, file)
        
        try:
            size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
        except OSError:
            size = "N/A"
            is_dir = "Unknown"

        result.append(f'- {name}: file_size={size}, is_dir={is_dir}')

    final_output = "\n".join(result)
    return final_output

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
