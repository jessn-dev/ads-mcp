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

def configure_claude_desktop(command_path, args, env_dict):
    config_path = get_claude_desktop_config_path()
    
    if not config_path or not config_path.parent.exists():
        print("Claude Desktop app data folder not found. Skipping Claude Desktop setup.")
        return False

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

    config_data["mcpServers"]["ads-mcp-server"] = {
        "command": command_path,
        "args": args,
        "env": env_dict
    }

    with open(config_path, "w") as f:
        json.dump(config_data, f, indent=2)

    print("Successfully added ads-mcp-server to Claude Desktop configuration!")
    return True

def configure_claude_cli(command_path, args, env_dict):
    claude_path = shutil.which("claude")
    if not claude_path:
        print("Claude CLI ('claude' command) not found on PATH. Skipping Claude CLI setup.")
        return False
        
    print("Found Claude CLI! Configuring...")
    try:
        env_vars = os.environ.copy()
        env_vars.update(env_dict)
        
        cmd = [claude_path, "mcp", "add", "ads-mcp-server", "--", command_path] + args
        subprocess.run(cmd, env=env_vars, check=True, capture_output=True)
        print("Successfully added ads-mcp-server to Claude CLI!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to add to Claude CLI: {e.stderr.decode('utf-8')}")
        return False
    except Exception as e:
        print(f"An error occurred while configuring Claude CLI: {e}")
        return False

def do_setup():
    print("Configuring AI Clients...")
    
    # Check if we are running as a compiled PyInstaller executable
    if getattr(sys, 'frozen', False):
        command_path = sys.executable
        args = ["run"]
        env_dict = {}
        print(f"Running as compiled executable: {command_path}")
    else:
        # Running from source python script
        project_root = Path(__file__).parent.resolve()
        
        if platform.system() == "Windows":
            command_path = str(project_root / "venv" / "Scripts" / "python.exe")
        else:
            command_path = str(project_root / "venv" / "bin" / "python")
            
        args = ["-m", "ads_mcp_server.server"]
        env_dict = {"PYTHONPATH": str(project_root / "src")}
        print(f"Running from source: {command_path}")

    desktop_success = configure_claude_desktop(command_path, args, env_dict)
    cli_success = configure_claude_cli(command_path, args, env_dict)
    
    if not desktop_success and not cli_success:
        print("\nNote: We couldn't find an automatic way to configure your AI client.")
        print("Please refer to the README.md to configure it manually.")
    else:
        print("\nSetup complete! You can now restart Claude Desktop/CLI.")

if __name__ == "__main__":
    do_setup()
