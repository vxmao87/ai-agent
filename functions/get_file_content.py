import os
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    # Creates the relative path
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # Checks if absolute path to directory is within boundaries of working directory
    if os.path.abspath(working_directory) not in abs_file_path:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

    # Checks if the given file path is not a file path
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    # Reads and prints up to 10,000 characters of the file
    with open(abs_file_path, "r") as file:
        content = file.read()
        file_content_string = content[:MAX_CHARS] + (f'[...File "{file_path}" truncated at 10000 characters]' 
                                                     if len(content) > MAX_CHARS else "")
        return file_content_string