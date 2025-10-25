import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    # Creates the absolute paths path
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # Checks if absolute path to directory is within boundaries of working directory
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    # Check if the file exists
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    
    # Chceck if the file ends with .py, since we want to run our files
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    # Attempts to execute the Python file
    try:
        commands = ['python', abs_file_path]
        if args:
            commands.extend(args)
        completed_process = subprocess.run(
            commands,
            timeout=30,
            capture_output=True,
            text=True,
            cwd=abs_working_dir
        )
        completed_message = []
        if completed_process.stdout:
            print(completed_process.stdout, end="")
            completed_message.append(f'STDOUT:\n{completed_process.stdout}')
        if completed_process.stderr:
            print(completed_process.stderr, end="")
            completed_message.append(f'STDERR:\n{completed_process.stderr}')

        if completed_process.returncode != 0:
            completed_message.append(f"Process exited with code {completed_process.returncode}")

        return "\n".join(completed_message) if completed_message else "No output produced."
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)
    
