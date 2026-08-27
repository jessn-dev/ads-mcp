e@echo off
echo ==========================================
echo  Ads MCP Server Installer (Windows)
echo ==========================================
echo.

cd /d "%~dp0"

set "UV_INSTALL_DIR=%~dp0.uv"

echo [1/3] Downloading installer engine...
if not exist "%UV_INSTALL_DIR%\uv.exe" (
    powershell -ExecutionPolicy ByPass -c "$env:UV_INSTALL_DIR='%UV_INSTALL_DIR%'; irm https://astral.sh/uv/install.ps1 | iex" >nul 2>&1
)

echo [2/3] Setting up local environment (Downloading Python automatically if needed)...
:: uv will automatically download a standalone Python 3.14 if the user doesn't have it
"%UV_INSTALL_DIR%\uv.exe" venv venv --python 3.14 >nul 2>&1
call venv\Scripts\activate.bat
"%UV_INSTALL_DIR%\uv.exe" pip install -e . --quiet
echo Environment setup complete!

echo [3/3] Configuring AI Clients (Claude Desktop ^& CLI)...
:: Run the setup script using the local python that uv just provided
venv\Scripts\python.exe setup_claude.py

echo.
echo ==========================================
echo  Installation Complete!
echo ==========================================
echo You can now close this window and restart Claude Desktop.
pause
