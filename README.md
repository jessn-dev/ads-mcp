# Ads AI Assistant (MCP Server)

Welcome! This tool connects your favorite AI Assistant (like **Claude Desktop** or **Claude CLI**) directly to **Facebook Ads, LinkedIn Ads, Bing Ads, and Google Ads**. 

It allows you to simply chat with your AI to pull campaign insights, get recommendations for improving lead quality, and draft new campaigns—specifically tailored for the B2B SaaS (HR Software) industry in Southeast Asia.

---

## 🚀 How to Install (For Non-Coders)

You do not need to know how to code to install this! We have created a simple "One-Click" installer that does everything for you.

1. **Download this folder** to your computer. (On the GitHub page, click the green **"Code"** button and select **"Download ZIP"**. Once downloaded, double-click the ZIP file to extract it, and open that folder).
2. If you are on a **Mac**: Double-click the file named `install_mac.command`.
3. If you are on **Windows**: Double-click the file named `install_windows.bat`.

A black window will pop up. It will automatically download what it needs, securely add itself to your Claude Desktop app, and then tell you when it's finished. Once it says "Installation Complete!", you can close the window.

**Restart Claude Desktop**, and you are ready to go!

---

## 💬 How to Use It

Once installed, just open Claude Desktop and start chatting. Try asking things like:
* *"Can you analyze my Facebook Ads campaign insights?"*
* *"Please draft a new LinkedIn Ads campaign for HR software in Southeast Asia."*
* *"Can you suggest how I should split a $10,000 budget across Google, LinkedIn, and Facebook based on past performance?"*

**Providing Your Passwords (Tokens):**
The first time you ask the AI to do something with your ads, it will realize it doesn't have your login token. **The AI will ask you for it in the chat.** 
Just paste your token into the chat. The AI will securely save it into its temporary memory for the duration of your session.

---

## 🛡️ Security & Privacy Information

We built this with strict enterprise-grade security rules so it is completely safe to run on a company laptop. 

1. **No Admin Rights Needed:** This tool runs like a normal app. It never asks for "Root" or "Admin" passwords, and it cannot change your computer's core settings.
2. **"Burn After Reading" Tokens:** When you give the AI your Ad tokens, it does *not* save them to a file or a keychain. It keeps them entirely in temporary computer memory (RAM). The exact second you close Claude (or restart your computer), **the tokens are completely destroyed.** You will need to provide them again the next time you use it. This guarantees zero lingering access.
3. **The Sandbox (Artifact Isolation):** If you ask the AI to save a campaign draft or a report for you, it is physically restricted from saving it to your Desktop, Documents, or anywhere else on your computer. It is trapped in a "Sandbox" and can only save files into the `workspace` folder located right next to this file. It cannot spy on or mess with any other files on your laptop.
