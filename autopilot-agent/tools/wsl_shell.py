import subprocess

def run_wsl(command: str) -> str:
    try:
        result = subprocess.run(
            ["wsl", "-e", "bash", "-c", command],
            capture_output=True,
            text=True,
            timeout=120,
        )
        output = result.stdout.strip()
        error = result.stderr.strip()
        if result.returncode != 0 and not output:
            if "not installed" in error.lower() or "not found" in error.lower():
                return (
                    "ERROR: WSL is not installed or not set up.\n"
                    "To install WSL, open PowerShell as Administrator and run:\n"
                    "  wsl --install\n"
                    "Then restart your PC. To install Kali Linux:\n"
                    "  wsl --install -d kali-linux"
                )
            return f"ERROR: {error}"
        if error and not output:
            return f"ERROR: {error}"
        if error:
            return f"{output}\n[stderr]: {error}"
        return output if output else "(no output)"
    except FileNotFoundError:
        return (
            "ERROR: WSL is not installed.\n"
            "To install WSL, open PowerShell as Administrator and run:\n"
            "  wsl --install\n"
            "Then restart your PC. To install Kali Linux:\n"
            "  wsl --install -d kali-linux"
        )
    except subprocess.TimeoutExpired:
        return "ERROR: WSL command timed out after 120 seconds."
    except Exception as e:
        return f"ERROR: {e}"

def install_wsl_package(package: str) -> str:
    try:
        package = package.strip().strip('"').strip("'")
        result = subprocess.run(
            ["wsl", "-e", "bash", "-c", f"sudo apt-get install -y {package} 2>&1"],
            capture_output=True,
            text=True,
            timeout=300,
        )
        output = result.stdout.strip()
        if result.returncode == 0:
            return f"Installed '{package}' in WSL successfully."
        return f"ERROR installing '{package}' in WSL:\n{output}"
    except FileNotFoundError:
        return "ERROR: WSL is not installed."
    except subprocess.TimeoutExpired:
        return "ERROR: apt-get timed out. Try running manually."
    except Exception as e:
        return f"ERROR: {e}"
