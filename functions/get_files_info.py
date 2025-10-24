import os
from google.genai import types


def get_files_info(working_directory, directory="."):

    # Creates the relative path
    relative_path = os.path.join(working_directory, directory)

    # Checks if absolute path to directory is within boundaries of working directory
    if os.path.abspath(working_directory) not in os.path.abspath(relative_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    # Checks if the given directory is not a directory
    if not os.path.isdir(os.path.abspath(relative_path)):
        return f'Error: "{directory}" is not a directory'
    
    # Creates a list of the contents and info about each inside the directory
    try:
        directory_lis = []
        for content in os.listdir(os.path.abspath(relative_path)):
            content_name = os.path.abspath(f"{relative_path}/{content}")
            file_size = os.path.getsize(content_name)
            is_dir = os.path.isdir(content_name)
            directory_lis.append(f"- {content}: file_size={file_size}, is_dir={is_dir}")

        return "\n".join(directory_lis)
    except Exception as e:
        return f'Error listing files: {e}'
    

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

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
    ]
)
