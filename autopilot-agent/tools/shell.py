import subprocess

def run_shell(command: str) -> str:
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", command],
            capture_output=True,
            text=True,
            timeout=60,
        )
        output = result.stdout.strip()
        error = result.stderr.strip()
        if error and not output:
            return f"ERROR: {error}"
        if error:
            return f"{output}\n[stderr]: {error}"
        return output if output else "(no output)"
    except subprocess.TimeoutExpired:
        return "ERROR: Command timed out after 60 seconds."
    except FileNotFoundError:
        try:
            result = subprocess.run(
                ["cmd", "/c", command],
                capture_output=True,
                text=True,
                timeout=60,
            )
            output = result.stdout.strip()
            error = result.stderr.strip()
            return output or error or "(no output)"
        except Exception as e:
            return f"ERROR: {e}"
    except Exception as e:
        return f"ERROR: {e}"
