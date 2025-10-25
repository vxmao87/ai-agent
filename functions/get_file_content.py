import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    # Creates the absolute paths path
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # Checks if absolute path to directory is within boundaries of working directory
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    # Checks if the given file path is not a file path
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    # Reads and prints up to 10,000 characters of the file
    with open(abs_file_path, "r") as file:
        content = file.read()
        file_content_string = content[:MAX_CHARS] + (f'[...File "{file_path}" truncated at 10000 characters]' 
                                                     if len(content) > MAX_CHARS else "")
        return file_content_string
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)