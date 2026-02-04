import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run a python file",
    parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="the file path to the python file to run",
        ),
        "args": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(
                type=types.Type.STRING,
            ),
            description="optional list of command-line arguments to pass to the script",
        ),
    },
    required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        # 1. make sure working_directory is absolute
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
       
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

        # Checks to make sure its running the correct file
        if not valid_target_dir: # If the file_path is outside the working_directory, return an error string
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py")  : # If the file name doesn't end with .py, return an error string:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args is not None:
            command.extend(args)
        
        result = subprocess.run(command,cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        output_parts = []

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        if (not result.stdout) and (not result.stderr):
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT:{result.stdout}")
            if result.stderr:
                output_parts.append(f"STDERR:{result.stderr}")

        final_string = "\n".join(output_parts)
        return final_string
    except Exception as e:
        return f"Error: executing Python file: {e}"   