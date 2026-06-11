import subprocess
import sys
import tempfile
import os

def run_python(code: str) -> str:
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py", delete=False, encoding="utf-8"
        ) as f:
            f.write(code)
            tmp_path = f.name

        result = subprocess.run(
            [sys.executable, tmp_path],
            capture_output=True,
            text=True,
            timeout=60,
        )
        output = result.stdout.strip()
        error = result.stderr.strip()

        os.unlink(tmp_path)

        if error and not output:
            return f"ERROR:\n{error}"
        if error:
            return f"OUTPUT:\n{output}\n\nSTDERR:\n{error}"
        return output if output else "(script ran with no output)"
    except subprocess.TimeoutExpired:
        return "ERROR: Script timed out after 60 seconds."
    except Exception as e:
        return f"ERROR: {e}"
