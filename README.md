
# 🚀 Simple Gitter: The Ultimate Guide

![Banner](https://images.unsplash.com/photo-1556075798-4825dfaaf498?auto=format&fit=crop&w=1200&q=80)

<div align="center">

![Version](https://img.shields.io/badge/Version-2.0.0-blue?style=for-the-badge&logo=github)
![Python](https://img.shields.io/badge/Python-3.8%2B-yellow?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Stable-success?style=for-the-badge)

**Manage your GitHub Repositories from the Terminal. Fast. Secure. Simple.**

[Installation](#-installation) • [Features](#-features) • [Troubleshooting](#-troubleshooting)

</div>

---

## 🧐 What is this?
**Simple Gitter** is a command-line automation tool that lets you:
1.  **Upload** a local folder to GitHub as a new repository instantly.
2.  **Delete** unwanted repositories permanently.

> [!NOTE]
> This tool works on **Linux**, **macOS**, and **Android (Termux)**.

---

## ⚡ Quick Start

### 1. Prerequisites
You need **Python 3** and **Git** installed.

```bash
# Arch / Manjaro
sudo pacman -S python git

# Debian / Ubuntu
sudo apt install python3 git

# Termux (Android)
pkg install python git
```

### 2. Installation
Save the script and make it executable:

```bash
# 1. Create the file (if you haven't already)
touch simple_gitter.py

# 2. Make it runnable
chmod +x simple_gitter.py
```

---

## 🔑 Configuration (First Run)

You cannot use your password. You need a **Personal Access Token**.

1.  Navigate to [GitHub Tokens (Classic)](https://github.com/settings/tokens).
2.  Click **Generate new token (classic)**.
3.  **Scopes Required:**
    * [x] `repo` (Full control)
    * [x] `delete_repo` (To delete repos)
4.  Copy the token (starts with `ghp_`).

> [!IMPORTANT]
> The tool will ask for this token **once** and save it securely to `~/.simple_gitter_config`.

---

## 🎮 Usage

Run the tool:
```bash
python3 simple_gitter.py
```

### Option 1: 📤 Upload Project
Turns a folder on your computer into a GitHub Repo.

1.  Select **Option 1**.
2.  Paste your folder path (e.g., `/home/me/my-website`).
3.  Name your repo (e.g., `my-website`).
4.  **Done!** The tool handles `git init`, `add`, `commit`, and `push`.

### Option 2: 🗑️ Delete Repository
Deletes a repository from your GitHub account.

1.  Select **Option 2**.
2.  Pick the repository number from the list.
3.  **Safety Check:** Type the repository name to confirm.

> [!WARNING]
> This action is **permanent**. There is no undo button.

---

## 📂 Project Structure

This is how the tool organizes files on your system:

```text
/home/user/
├── 📄 simple_gitter.py       # The script
├── ⚙️ .simple_gitter_config  # Your saved token (hidden)
└── 📁 your-project/          # The folder you want to upload
```

---

## 🔧 Troubleshooting

<details>
<summary><strong>❌ Error: Authentication Failed</strong></summary>

Your token might be invalid. Reset it by running:
<code>rm ~/.simple_gitter_config</code>
Then run the script again.
</details>

<details>
<summary><strong>❌ Error: 403 Forbidden on Delete</strong></summary>

Your token is missing permissions. Go to GitHub Settings and ensure the <code>delete_repo</code> box is checked for your token.
</details>

<details>
<summary><strong>❌ Error: Git Remote Exists</strong></summary>

The folder already has git connected. The tool attempts to overwrite this, but if it fails, manually delete the hidden <code>.git</code> folder inside your project.
</details>

---

<div align="center">
  <sub>Made with ❤️ for the Command Line</sub>
</div>
