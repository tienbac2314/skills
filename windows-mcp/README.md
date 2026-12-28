# Windows-MCP Setup & Installation Guide

This guide explains how to install, upgrade, configure, and verify [`CursorTouch/Windows-MCP`](https://github.com/CursorTouch/Windows-MCP) (`v0.9.1`) and optional companion [`windows-use`](https://pypi.org/project/windows-use/) on Windows 10/11.

Companion agent instructions live in [`SKILL.md`](SKILL.md).

---

## 1. Prerequisites

- **OS:** Windows 10 or Windows 11 (earlier Windows versions are not supported by Python 3.14+).
- **Package manager:** [`uv`](https://docs.astral.sh/uv/) (`pip install uv` or `irm https://astral.sh/uv/install.ps1 | iex`).
- **Python:** 3.14+ (`uv` downloads and manages it automatically with `--python 3.14`).

---

## 2. Installation & Upgrade

### A. Install or Upgrade `windows-mcp`

```powershell
# Stop existing service if upgrading (Windows locks .exe/.pyd files while running)
windows-mcp uninstall

# Install/upgrade to v0.9+ on Python 3.14
uv tool install --force --python 3.14 windows-mcp

# Optional: include Windows OCR extra for Snapshot(ocr=True)
uv tool install --force --python 3.14 "windows-mcp[ocr]"
```

### B. Install Interactive Background Service (Session 1)

Running as a per-user Scheduled Task ensures `windows-mcp` executes in your logged-in interactive desktop session (Session 1 `WinSta0\Default`) instead of a headless background shell (Session 0), and avoids cold-start timeouts in MCP clients:

```powershell
windows-mcp install --force
```

- **Scheduled Task:** `windows-mcp-server` (interactive only, starts now and at every login)
- **Transport:** `streamable-http` on `http://127.0.0.1:8000/mcp`
- **Logs:** `%USERPROFILE%\.windows-mcp\server.log` and `%USERPROFILE%\.windows-mcp\server.error.log`
- **Remove:** `windows-mcp uninstall`

### C. Optional: `windows-use` Companion Agent

> **Dependency pin:** `windows-use` requires `mistralai<2.0.0` due to a breaking import change in `mistralai>=2.0.0`.

```powershell
uv tool install windows-use --with "mistralai<2.0.0"
windows-use --help
```

---

## 3. MCP Client Configuration

Replace `<USERNAME>` with your Windows username. Run `Get-Command windows-mcp` if your tool bin path differs.

### Antigravity (AGY) — `~/.gemini/config/mcp_config.json`

Option A — Connect to the interactive background HTTP service (recommended):

```json
{
  "mcpServers": {
    "windows-mcp": {
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

Option B — Local stdio:

```json
{
  "mcpServers": {
    "windows-mcp": {
      "command": "C:\\Users\\<USERNAME>\\.local\\bin\\windows-mcp.exe",
      "args": ["serve"]
    }
  }
}
```

### Gemini CLI — `~/.gemini/settings.json`

```json
{
  "mcpServers": {
    "windows-mcp": {
      "command": "C:\\Users\\<USERNAME>\\.local\\bin\\windows-mcp.exe",
      "args": ["serve"]
    }
  }
}
```

### Claude Code

```powershell
claude mcp add --transport stdio windows-mcp -- C:\Users\<USERNAME>\.local\bin\windows-mcp.exe serve
```

If cold-starting via `uvx` instead of pre-installing, raise timeout: `$env:MCP_TIMEOUT = "120000"; claude`.

**WSL bridge** (run inside WSL terminal; server still runs on Windows):

```bash
claude mcp add windows-mcp --transport stdio -s user -- powershell.exe -Command "C:\Users\<USERNAME>\.local\bin\windows-mcp.exe serve"
```

### Codex — `~/.codex/config.toml`

```toml
[mcp_servers.windows-mcp]
command = "C:\\Users\\<USERNAME>\\.local\\bin\\windows-mcp.exe"
args = ["serve"]
startup_timeout_sec = 60
```

### Claude Desktop — `claude_desktop_config.json`

For the Microsoft Store (MSIX) version, edit `%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\claude_desktop_config.json` and use the full executable path:

```json
{
  "mcpServers": {
    "windows-mcp": {
      "command": "C:\\Users\\<USERNAME>\\.local\\bin\\windows-mcp.exe",
      "args": ["serve"]
    }
  }
}
```

---

## 4. Verification

```powershell
uv tool list
windows-mcp --help
Invoke-WebRequest -Uri "http://127.0.0.1:8000" -UseBasicParsing   # 404 = server is listening
```

Check the live MCP endpoint and tool list (`mcp` 2.x yields a 2-tuple `(r, w)` from `streamable_http_client`):

```powershell
C:\Users\<USERNAME>\AppData\Roaming\uv\tools\windows-mcp\Scripts\python.exe -c "import asyncio, importlib.metadata; from mcp.client.session import ClientSession; from mcp.client.streamable_http import streamable_http_client; print('version:', importlib.metadata.version('windows-mcp'));
async def main():
    async with streamable_http_client('http://127.0.0.1:8000/mcp') as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            t = await s.list_tools()
            print('tool_count:', len(t.tools), [x.name for x in t.tools])
asyncio.run(main())"
```

*(Note: on `mcp` 1.x, unpack 3 values `(r, w, _)` instead of `(r, w)`.)*

---

## 5. Configuration & Security

Store persistent settings in `~/.windows-mcp/config.toml` (CLI flags override env vars, env vars override TOML):

```toml
[server]
transport = "streamable-http"
host = "127.0.0.1"
port = 8000
language = "en"   # "en", "auto", or tag like "zh-CN"

[control]
enabled = true
policy = "relaxed"   # "relaxed", "balanced", or "strict"
idle_timeout_seconds = 10.0
consent_countdown_seconds = 10

[tools]
exclude = []   # e.g. ["PowerShell", "Registry"]
```

- **Disable telemetry:** set `ANONYMIZED_TELEMETRY=false`.
- **Disable unused tools:** `windows-mcp serve --exclude-tools "PowerShell,Registry"`.
- **Remote HTTP access:** always enable `--auth-key`, `--ip-allowlist`, and TLS (`--ssl-certfile`, `--ssl-keyfile`) or OAuth 2.0 + PKCE (`--oauth-client-id`, `--oauth-client-secret`, `--oauth-public-url`).
- **Trusted VM only:** `--no-control` disables desktop ownership gating.
- **Note:** `windows-mcp install --force` may take ~15-30s on first Python 3.14 startup before port 8000 begins listening.

---

## 6. Installing This Skill

```bash
# Antigravity (AGY)
cp -r windows-mcp ~/.gemini/config/skills/

# Universal Agents (Codex / Claude Code / OpenCode)
cp -r windows-mcp ~/.agents/skills/
```
