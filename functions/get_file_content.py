import os
from config import MAX_CHARS 
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of the file in a specified directory relative to the working directory, providing an abbreviated view of its content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)

def get_file_content(working_directory, file_path):
    try:

        # 1. make sure working_directory is absolute
        working_dir_abs = os.path.abspath(working_directory)
        # 2. join it with the requested directory
        #combined = os.path.join(working_dir_abs, directory)
        # 3. clean the path ("..", extra slashes, etc.)
        #target_dir = os.path.normpath(combined)
    
        # together 2 and 3
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Read the file and return its contents as a string
        
        with open(target_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return file_content_string
        return file_content_string
    
    except Exception as e:
        return f"Error: {e}"