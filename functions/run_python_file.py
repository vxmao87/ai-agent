import os
import subprocess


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
    
    print("I got here!!!")
    
    # Attempts to execute the Python file
    try:
        print("Now I'm here!")
        print(args)
        print(abs_file_path)
        print(working_directory)
        completed_process = subprocess.run(args, timeout=30, capture_output=True, input=abs_file_path, shell=True)
        completed_message = f'STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}'
        completed_message += f'\nProcess exited with code {completed_process.returncode}' if completed_process.returncode != 0 else ""
        completed_message += f'\nNo output produced' if not completed_process.stdout else ""
        return completed_message
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
