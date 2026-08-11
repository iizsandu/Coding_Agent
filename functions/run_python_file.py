import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file relative to the working directory, with optional arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": ["array", "null"],
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
        },
    },
}

def run_python_file(
        working_directory: str,
        file_path: str,
        args: list[str] | None = None
    ) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', target_file_path]
        if args:
            command.extend(args)

        result = subprocess.run(command,
                                cwd=working_dir_abs,
                                capture_output=True,
                                text=True,
                                timeout=30)

        output = []

        if result.stdout:
            output.append(f'STDOUT: {result.stdout}')
        if result.stderr:
            output.append(f'STDERR: {result.stderr}')
        if result.returncode != 0:
            output.append(f'Error:Process exited with return code {result.returncode}')
        if not output:
            return "No output was produced by the script."

        return "\n".join(output)

    except Exception as e: 
        return f'Error: {e}'