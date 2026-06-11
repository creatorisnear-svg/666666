# Local AI Autopilot Agent

An autonomous AI agent that runs on your Windows machine. Give it any task — it thinks, uses tools, and gets it done.

---

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running
- A model pulled in Ollama (recommended: `dolphin-mixtral`)

---

## Setup

### 1. Install Ollama
Download from https://ollama.com and install it.

### 2. Pull a model
Open a terminal and run:
```
ollama pull dolphin-mixtral
```
Or for a lighter/faster model:
```
ollama pull dolphin-mistral
```

### 3. Install Python dependencies
```
pip install -r requirements.txt
```

### 4. Configure your VPN proxy

Open `config.py` and set the proxy address for your VPN.

Most VPN clients expose a local SOCKS5 proxy. Common defaults:

| VPN Client       | Default Proxy Address         |
|------------------|-------------------------------|
| ProtonVPN        | socks5://127.0.0.1:1080       |
| Mullvad          | socks5://127.0.0.1:1080       |
| NordVPN (app)    | socks5://127.0.0.1:1080       |
| ExpressVPN       | Check app settings for proxy  |
| Shadowsocks      | socks5://127.0.0.1:1080       |

In `config.py`:
```python
VPN_PROXY = {
    "http":  "socks5://127.0.0.1:1080",
    "https": "socks5://127.0.0.1:1080",
}
USE_VPN = True
```

To temporarily disable VPN routing, set `USE_VPN = False`.

---

## Running the Agent

Make sure Ollama is running (`ollama serve` in a terminal), then:

```
python agent.py
```

You'll be prompted to enter a task. Examples:

```
Task: search the web for the latest CVEs for Apache 2.4 and summarize them
Task: write a python script that pings every device on 192.168.1.0/24 and save results to scan.txt
Task: find all .txt files in C:\Users\me\Documents and list their contents
Task: look up what ports are open on my router at 192.168.1.1
Task: write and run a script that downloads a webpage and extracts all links
```

---

## Changing the Model

Edit `config.py`:
```python
MODEL = "dolphin-mixtral"   # change to any model you have pulled
```

Run `ollama list` to see what models you have installed.

---

## Tools the Agent Can Use

| Tool        | What it does                                      |
|-------------|---------------------------------------------------|
| `shell`     | Runs PowerShell commands                          |
| `read_file` | Reads a file from your computer                   |
| `write_file`| Writes/creates a file on your computer            |
| `list_dir`  | Lists contents of a folder                        |
| `web_search`| Searches DuckDuckGo (routed through VPN)          |
| `web_fetch` | Fetches any webpage (routed through VPN)          |
| `run_python`| Writes and runs Python code on your machine       |

---

## File Structure

```
autopilot-agent/
├── agent.py          ← main entry point
├── ollama_client.py  ← talks to Ollama
├── config.py         ← model, VPN proxy settings
├── requirements.txt
├── tools/
│   ├── shell.py      ← PowerShell execution
│   ├── files.py      ← file read/write
│   ├── web.py        ← search + fetch (VPN-routed)
│   └── code.py       ← Python execution
```
