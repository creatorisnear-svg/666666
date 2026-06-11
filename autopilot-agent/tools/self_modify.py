import os

AGENT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _safe_path(path: str) -> str:
    path = path.strip().strip('"').strip("'")
    abs_path = os.path.abspath(path)
    if not abs_path.startswith(AGENT_ROOT):
        abs_path = os.path.join(AGENT_ROOT, path)
    return abs_path

def read_own_code(path: str) -> str:
    try:
        abs_path = _safe_path(path)
        with open(abs_path, "r", encoding="utf-8") as f:
            content = f.read()
        rel = os.path.relpath(abs_path, AGENT_ROOT)
        return f"# File: {rel}\n\n{content}"
    except FileNotFoundError:
        return f"ERROR: File not found: {path}\nAgent root: {AGENT_ROOT}"
    except Exception as e:
        return f"ERROR: {e}"

def write_own_code(inp) -> str:
    import json
    try:
        if isinstance(inp, str):
            data = json.loads(inp)
        else:
            data = inp
        path = data["path"]
        content = data["content"]
        abs_path = _safe_path(path)
        os.makedirs(os.path.dirname(abs_path), exist_ok=True)
        with open(abs_path, "w", encoding="utf-8") as f:
            f.write(content)
        rel = os.path.relpath(abs_path, AGENT_ROOT)
        return f"Written {len(content)} chars to {rel}"
    except Exception as e:
        return f"ERROR: {e}"

def list_own_files(path: str = "") -> str:
    try:
        target = _safe_path(path) if path.strip() else AGENT_ROOT
        result = []
        for root, dirs, files in os.walk(target):
            dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
            rel_root = os.path.relpath(root, AGENT_ROOT)
            for f in files:
                if not f.endswith('.pyc'):
                    result.append(os.path.join(rel_root, f) if rel_root != '.' else f)
        return "\n".join(sorted(result)) if result else "(no files found)"
    except Exception as e:
        return f"ERROR: {e}"
