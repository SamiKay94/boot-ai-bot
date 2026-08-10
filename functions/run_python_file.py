import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        absolute_file_path = os.path.abspath(target_file)

        # 1. Prüfen, ob die Datei innerhalb des working_directory liegt
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # 2. Prüfen, ob die Datei existiert und eine reguläre Datei ist
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # 3. Prüfen, ob die Endung .py ist
        _, file_extension = os.path.splitext(target_file)
        if file_extension != ".py":
            return f'Error: "{file_path}" is not a Python file'

        # Command aufbauen
        command = ["python3", absolute_file_path]
        if args:
            command.extend(args)

        # Process ausführen
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        output_parts = []

        # Returncode prüfen
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        # Output verarbeiten
        stdout = result.stdout.strip() if result.stdout else ""
        stderr = result.stderr.strip() if result.stderr else ""

        if not stdout and not stderr:
            output_parts.append("No output produced")
        else:
            if stdout:
                output_parts.append(f"STDOUT:\n{stdout}")
            if stderr:
                output_parts.append(f"STDERR:\n{stderr}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs or executes a specified Python file relative to the working directory and returns its output (STDOUT and STDERR). Use this when the user says run or execute, such as 'run main.py'.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file (.py) to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional command-line arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}
