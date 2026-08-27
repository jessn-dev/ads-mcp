<div align="center">
  <h1>Ads AI Assistant</h1>
  <p><b>Connect your AI directly to your Ad Platforms (via MCP).</b></p>
  
  <a href="https://github.com/jessn-dev/ads-mcp/releases/latest">
    <img src="https://img.shields.io/github/v/release/jessn-dev/ads-mcp?color=blue&label=Download" alt="Latest Release">
  </a>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey" alt="Platforms">
  <img src="https://img.shields.io/badge/Security-Ephemeral%20Tokens-success" alt="Security">
</div>

---

**Ads AI Assistant** is a Model Context Protocol (MCP) server that connects AI Assistants (like **Claude Desktop** or **Claude CLI**) directly to **Facebook Ads, LinkedIn Ads, Bing Ads, and Google Ads**. 

Chat naturally with your AI to pull campaign insights, get recommendations for improving lead quality, and draft new campaigns—specifically tailored for the B2B SaaS (HR Software) industry in Southeast Asia.

## 📥 Downloads

Ready to get started? Download the latest standalone executable for your operating system:

* 🍎 **[macOS (.dmg)](https://github.com/jessn-dev/ads-mcp/releases/latest)**
* 🪟 **[Windows (.exe)](https://github.com/jessn-dev/ads-mcp/releases/latest)**
* 🐧 **[Linux (.deb)](https://github.com/jessn-dev/ads-mcp/releases/latest)**

---

## 🚀 How to Install (Zero Setup)

No coding required. Just download the file for your operating system from the releases page and double-click it. 

The executable acts as a smart installer that will automatically:
1. Detect your Claude Desktop or Claude CLI installation.
2. Register itself securely.
3. Prompt you when finished.

Once you restart Claude Desktop, the Ads integration is live!

---

## 💬 Usage Examples

Once installed, just open Claude Desktop and start chatting. Try asking things like:
- *"Can you analyze my Facebook Ads campaign insights?"*
- *"Please draft a new LinkedIn Ads campaign for HR software in Southeast Asia."*
- *"Can you suggest how I should split a $10,000 budget across Google, LinkedIn, and Facebook based on past performance?"*

> [!NOTE]
> **Providing Your Passwords (Tokens):**
> The first time you ask the AI to do something with your ads, it will realize it doesn't have your login token. The AI will ask you for it directly in the chat. Just paste it in!

---

## 🛡️ Security & Privacy

We built this with strict enterprise-grade security rules so it is completely safe to run on a company laptop.

* **No Admin Rights Needed:** This tool runs entirely in user-space. It never asks for "Root" or "Admin" passwords, and it cannot change your computer's core settings.
* **"Burn After Reading" Tokens:** We do *not* save your Ad tokens to a file or keychain. They are kept entirely in temporary computer memory (RAM). The exact second you close Claude (or restart your computer), the tokens are completely destroyed.
* **Artifact Isolation (Sandbox):** If you ask the AI to save a campaign draft, it is physically restricted from saving it to your Desktop or Documents. It is trapped in a strict sandbox and can only read/write files inside its own `workspace` folder.
