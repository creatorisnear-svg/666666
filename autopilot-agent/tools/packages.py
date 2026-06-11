import subprocess
import sys

def install_package(package: str) -> str:
    try:
        package = package.strip().strip('"').strip("'")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", package],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if result.returncode == 0:
            lines = [l for l in result.stdout.strip().splitlines() if l.strip()]
            summary = lines[-1] if lines else "Installed successfully."
            return f"Installed '{package}': {summary}"
        else:
            return f"ERROR installing '{package}':\n{result.stderr.strip()}"
    except subprocess.TimeoutExpired:
        return f"ERROR: pip install timed out for '{package}'."
    except Exception as e:
        return f"ERROR: {e}"
