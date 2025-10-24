import os
from google.genai import types


def write_file(working_directory, file_path, content):
    # Creates the absolute paths path
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # Checks if absolute path to directory is within boundaries of working directory
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # Creates the directory if it does not exist
    if not os.path.exists(abs_file_path):
        try:
            os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
        except Exception as e:
            return f"Error: creating directory: {e}"
        
    # Exits the program if the absolute file path is actually a directory
    if os.path.exists(abs_file_path) and os.path.isdir(abs_file_path):
        return f'Error: "{file_path}" is a directory, not a file'
    
    # Writes the content to an existing file, or creates it before writing to it
    try:
        with open(abs_file_path, "w") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception:
        return f'Error: Cannot write to "{file_path}", unknown error occured.'
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file that is within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write content to. If one does not exist, the file and its directories are created.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content that is to be written (or overwritten) into the given file.",
            ),
        },
    ),
)
