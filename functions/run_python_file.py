from google.genai import types
import os
import subprocess
import config

def run_python_file(working_directory, file_path, args=[]):

    full_path = os.path.abspath(os.path.join(working_directory, file_path))
    abs_working_dir = os.path.abspath(working_directory)

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    if not os.path.isfile(full_path):
        return f'Error: "{file_path}" is not a file'

    try:
        output = subprocess.run(["python", full_path] + args, timeout=config.MAX_TIME_SEC, capture_output=True)
        out = output.stdout
        err = output.stderr
        code = output.returncode

        return f"STDOUT: {out}, STDERR: {err}, {'Process exited with code ' + str(code) if code != 0 else ''}" if out or err else "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the given python file with the given arguments(if any), constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory. If not provided it returns an error.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The arguments to be passed to the python file(if any is needed)",
            ),
        },
        required=["file_path"],
    ),
)
