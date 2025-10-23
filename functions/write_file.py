import os


def write_file(working_directory, file_path, content):
    # Creates the relative path
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # Checks if absolute path to directory is within boundaries of working directory
    if os.path.abspath(working_directory) not in abs_file_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # writes the content to an existing file, or creates it before writing to it. Handles unknown errors
    try:
        with open(abs_file_path, "w") as file:
            file.write(content)
    except Exception:
        return f'Error: Cannot write to "{file_path}", unknown error occured.'
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
