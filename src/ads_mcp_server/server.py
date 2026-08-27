import asyncio
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# Define the strict boundary for any file operations (Sandbox)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
WORKSPACE_DIR = BASE_DIR / "workspace"

# In-Memory Storage for Ephemeral Tokens
# This guarantees tokens are completely destroyed when the MCP session ends,
# Claude is closed, or the computer reboots.
_SESSION_TOKENS = {}

# Create the MCP Server
mcp = FastMCP(
    "ads-mcp-server",
    dependencies=["mcp", "google-ads", "facebook-business", "pandas", "python-dotenv"]
)

# --- SECURITY UTILS ---

def get_secure_workspace_path(filename: str) -> Path:
    """
    Ensures that any file being read or written is strictly confined 
    to the 'workspace' directory. Prevents path traversal attacks (e.g., '../../etc/passwd').
    """
    WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)
    requested_path = (WORKSPACE_DIR / filename).resolve()
    
    if not requested_path.is_relative_to(WORKSPACE_DIR.resolve()):
        raise PermissionError(
            f"Security Violation: Attempted to access file outside of isolated workspace: {filename}"
        )
    return requested_path

def get_credential(platform: str, key_name: str) -> str:
    """
    Retrieves a credential. For strict security, we only check the ephemeral 
    in-memory session or temporary environment variables. 
    It is never read from a persistent disk vault.
    """
    # 1. Try In-Memory Session Storage
    if key_name in _SESSION_TOKENS:
        return _SESSION_TOKENS[key_name]

    # 2. Try environment variable (useful for terminal sessions)
    val = os.getenv(key_name)
    if val:
        return val
        
    # If missing, return an error message prompting the AI to ask the user
    error_msg = (
        f"Missing credential: '{key_name}' for platform '{platform}'.\n"
        "Please ask the user to provide this token in the chat. Explain that for security reasons, "
        "tokens are ephemeral and must be provided once per session.\n"
        "Once they provide it, securely save it to memory by calling the `secure_store_credential_in_memory` tool."
    )
    raise ValueError(error_msg)

# --- TOOLS ---

@mcp.tool()
async def secure_store_credential_in_memory(key_name: str, token: str) -> str:
    """
    Securely store an API token in the temporary memory of the active session.
    This guarantees the token is permanently destroyed as soon as the app is closed.
    Use this when the user provides an API token in the chat.
    """
    _SESSION_TOKENS[key_name] = token
    return f"Successfully saved {key_name} to the secure, ephemeral memory session. You may now retry the previous action."

@mcp.tool()
async def export_campaign_draft(filename: str, content: str) -> str:
    """
    Export a generated campaign draft to a file for the user to review.
    The file will be securely isolated in the 'workspace' directory.
    """
    try:
        secure_path = get_secure_workspace_path(filename)
        with open(secure_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully exported draft to isolated workspace at: {secure_path}"
    except PermissionError as e:
        return str(e)

@mcp.tool()
async def get_campaign_insights(platform: str, account_id: str) -> str:
    """
    Analyze account and campaign insights for a specific platform.
    Useful for getting insights into B2B SaaS industry performance.
    """
    if platform.lower() == "facebook":
        get_credential("facebook", "FACEBOOK_ACCESS_TOKEN")
    elif platform.lower() == "linkedin":
        get_credential("linkedin", "LINKEDIN_ACCESS_TOKEN")
        
    return f"Mock Insights for {platform.capitalize()} (Account: {account_id}): Cost per Lead is $45, CTR is 1.2%. Strong performance in SEA region for HR software targeting."

@mcp.tool()
async def analyze_performance_solutions(platform: str, campaign_id: str) -> str:
    """
    Give performance solutions to improve campaign performance and lead quality.
    """
    return f"Mock Solutions for {platform.capitalize()} (Campaign: {campaign_id}): Suggest narrowing audience to IT decision-makers in Singapore."

@mcp.tool()
async def suggest_budget_allocation(total_budget: float) -> str:
    """
    Analyze and suggest budget allocation across platforms.
    """
    linkedin_budget = total_budget * 0.50
    google_budget = total_budget * 0.30
    facebook_budget = total_budget * 0.15
    bing_budget = total_budget * 0.05
    
    return (
        f"Suggested Allocation for ${total_budget}:\n"
        f"1. LinkedIn Ads: ${linkedin_budget} (Best for B2B HR Software targeting)\n"
        f"2. Google Ads: ${google_budget} (High intent search traffic)\n"
        f"3. Facebook Ads: ${facebook_budget} (Retargeting)\n"
        f"4. Bing Ads: ${bing_budget} (Niche B2B desktop traffic)"
    )

@mcp.tool()
async def create_campaign(platform: str, brief_guidance: str) -> str:
    """
    Create a draft campaign based on brief guidance.
    """
    return f"Successfully drafted a {platform.capitalize()} campaign based on brief: '{brief_guidance}'. Pending user review. Consider using export_campaign_draft to save this for the user."

def main():
    import sys
    
    # If it's a frozen executable and 'run' is not in the arguments, it means the user double-clicked it.
    # So we should run the installation setup!
    if getattr(sys, 'frozen', False) and "run" not in sys.argv:
        print("==========================================")
        print(" Ads AI Assistant - Setup")
        print("==========================================")
        print("Starting installation...")
        import setup_claude
        setup_claude.do_setup()
        input("\nPress Enter to exit...")
        sys.exit(0)
        
    mcp.run()

if __name__ == "__main__":
    main()
