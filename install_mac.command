#!/bin/bash
echo "=========================================="
echo " Ads MCP Server Installer (Mac)"
echo "=========================================="
echo ""

# Get the absolute path of the directory this script is in
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

# Set up a local folder for the uv installer engine
export UV_INSTALL_DIR="$DIR/.uv"
export PATH="$UV_INSTALL_DIR:$PATH"

echo "[1/3] Downloading installer engine..."
if [ ! -f "$UV_INSTALL_DIR/uv" ]; then
    curl -LsSf https://astral.sh/uv/install.sh | sh > /dev/null 2>&1
fi

echo "[2/3] Setting up local environment (Downloading Python automatically if needed)..."
# uv will automatically download a standalone Python 3.14 if the user doesn't have it
"$UV_INSTALL_DIR/uv" venv venv --python 3.14 > /dev/null 2>&1
source venv/bin/activate
"$UV_INSTALL_DIR/uv" pip install -e . --quiet
echo "Environment setup complete!"

echo "[3/3] Configuring AI Clients (Claude Desktop & CLI)..."
# Run the setup script using the local python that uv just provided
./venv/bin/python setup_claude.py

echo ""
echo "=========================================="
echo " Installation Complete!"
echo "=========================================="
echo "You can now close this terminal window and restart Claude Desktop."
read -p "Press Enter to exit..."
