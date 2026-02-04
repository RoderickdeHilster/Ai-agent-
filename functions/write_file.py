import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write to a file",
    parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="path to the file to write, relative to the working directory",
        ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="the full text content to write into the file",
        ),
    },
    required=["file_path", "content"],
    ),
)

def write_file(working_directory, file_path, content):
    try:
        # 1. make sure working_directory is absolute
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
       
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        if not valid_target_dir: # If the file_path is outside the working_directory, return an error string
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_path): #if the file_path points to an existing directory (this is what os.path.isdir() checks for), return an error string
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        #Make sure that all parent directories of the file_path exist
        parent_dir = os.path.dirname(target_path)
        os.makedirs(parent_dir, exist_ok=True)

        # Open the file and write the content to it
        with open(target_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"