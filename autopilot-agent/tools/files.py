import os
import json

def read_file(path: str) -> str:
    try:
        path = path.strip().strip('"').strip("'")
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
        if len(content) > 8000:
            return content[:8000] + f"\n... [truncated, file is {len(content)} chars total]"
        return content
    except FileNotFoundError:
        return f"ERROR: File not found: {path}"
    except Exception as e:
        return f"ERROR: {e}"

def write_file(inp) -> str:
    try:
        if isinstance(inp, str):
            data = json.loads(inp)
        else:
            data = inp
        path = data["path"].strip().strip('"').strip("'")
        content = data["content"]
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Written to {path} ({len(content)} chars)"
    except Exception as e:
        return f"ERROR: {e}"

def list_dir(path: str) -> str:
    try:
        path = path.strip().strip('"').strip("'") or "."
        entries = os.listdir(path)
        result = []
        for entry in sorted(entries):
            full = os.path.join(path, entry)
            kind = "DIR" if os.path.isdir(full) else "FILE"
            size = os.path.getsize(full) if os.path.isfile(full) else ""
            result.append(f"[{kind}] {entry}" + (f"  ({size} bytes)" if size else ""))
        return "\n".join(result) if result else "(empty directory)"
    except Exception as e:
        return f"ERROR: {e}"
