import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:

        # 1. make sure working_directory is absolute
        working_dir_abs = os.path.abspath(working_directory)
        # 2. join it with the requested directory
        #combined = os.path.join(working_dir_abs, directory)
        # 3. clean the path ("..", extra slashes, etc.)
        #target_dir = os.path.normpath(combined)
    
        # together 2 and 3
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        lines = []
        for entry in os.listdir(target_dir):
            entry_path = os.path.join(target_dir, entry)
            dir_status = os.path.isdir(entry_path)
            file_size = os.path.getsize(entry_path)
            line = f"- {entry}: file_size={file_size} bytes, is_dir={dir_status}"
            lines.append(line)
        result = "\n".join(lines)
        return result
    except Exception as e:
        return f"Error: {e}"
