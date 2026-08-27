import os
import sys
import json
import platform
import subprocess
import shutil
from pathlib import Path

def get_claude_desktop_config_path():
    sys_platform = platform.system()
    if sys_platform == "Darwin": # macOS
        return Path.home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
    elif sys_platform == "Windows":
        return Path(os.environ.get("APPDATA", "")) / "Claude" / "claude_desktop_config.json"
    else:
        return None

def configure_claude_desktop(python_exe, project_root):
    config_path = get_claude_desktop_config_path()
    
    if not config_path or not config_path.parent.exists():
        print("Claude Desktop app data folder not found. Skipping Claude Desktop setup.")
        return False

    # Ensure config file exists
    if not config_path.exists():
        config_data = {"mcpServers": {}}
    else:
        try:
            with open(config_path, "r") as f:
                content = f.read().strip()
                config_data = json.loads(content) if content else {"mcpServers": {}}
        except json.JSONDecodeError:
            print("Error reading existing Claude Desktop configuration (Invalid JSON).")
            return False

    if "mcpServers" not in config_data:
        config_data["mcpServers"] = {}

    # Add our server to the config
    config_data["mcpServers"]["ads-mcp-server"] = {
        "command": python_exe,
        "args": ["-m", "ads_mcp_server.server"],
        "env": {
            "PYTHONPATH": str(project_root / "src")
        }
    }

    # Write back to file
    with open(config_path, "w") as f:
        json.dump(config_data, f, indent=2)

    print("Successfully added ads-mcp-server to Claude Desktop configuration!")
    return True

def configure_claude_cli(python_exe, project_root):
    # Check if claude CLI is installed globally
    claude_path = shutil.which("claude")
    if not claude_path:
        print("Claude CLI ('claude' command) not found on PATH. Skipping Claude CLI setup.")
        return False
        
    print("Found Claude CLI! Configuring...")
    try:
        # Run the claude mcp add command
        env_vars = os.environ.copy()
        env_vars["PYTHONPATH"] = str(project_root / "src")
        
        # We use the absolute path to the venv python to ensure the CLI runs the correct environment
        cmd = [claude_path, "mcp", "add", "ads-mcp-server", "--", python_exe, "-m", "ads_mcp_server.server"]
        subprocess.run(cmd, env=env_vars, check=True, capture_output=True)
        print("Successfully added ads-mcp-server to Claude CLI!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to add to Claude CLI: {e.stderr.decode('utf-8')}")
        return False
    except Exception as e:
        print(f"An error occurred while configuring Claude CLI: {e}")
        return False

def main():
    # Get absolute paths for the python executable and the server script
    project_root = Path(__file__).parent.resolve()
    
    if platform.system() == "Windows":
        python_exe = str(project_root / "venv" / "Scripts" / "python.exe")
    else:
        python_exe = str(project_root / "venv" / "bin" / "python")

    print("Configuring AI Clients...")
    desktop_success = configure_claude_desktop(python_exe, project_root)
    cli_success = configure_claude_cli(python_exe, project_root)
    
    if not desktop_success and not cli_success:
        print("\nNote: We couldn't find an automatic way to configure your AI client.")
        print("Please refer to the README.md to configure it manually.")

if __name__ == "__main__":
    main()
