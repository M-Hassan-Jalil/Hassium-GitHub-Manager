#!/usr/bin/env python3
"""
Simple Gitter - Robust Upload & Delete Tool
===========================================
A no-nonsense, text-based tool to upload folders or delete entire 
repositories on GitHub. No complex visuals, just functionality.
"""

import os
import sys
import json
import base64
import subprocess
import urllib.request
import urllib.error
import urllib.parse

# Configuration
CONFIG_FILE = os.path.expanduser("~/.simple_gitter_config")
GITHUB_API = "https://api.github.com"

def save_token(token):
    with open(CONFIG_FILE, "w") as f:
        f.write(token.strip())

def load_token():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return f.read().strip()
    return None

def api_request(token, method, endpoint, data=None):
    url = f"{GITHUB_API}{endpoint}"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "Simple-Gitter"
    }
    try:
        body = json.dumps(data).encode("utf-8") if data else None
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        with urllib.request.urlopen(req) as resp:
            # Handle 204 No Content (Common for DELETE)
            if resp.status == 204:
                return True, "Success"
            
            content = resp.read().decode()
            if not content:
                return True, {}
            return True, json.loads(content)
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}: {e.read().decode()}"
    except Exception as e:
        return False, str(e)

def get_repos(token):
    print("\nFetching repositories...")
    success, data = api_request(token, "GET", "/user/repos?sort=updated&per_page=30")
    if not success:
        print(f"Error: {data}")
        return []
    return data

def create_repo(token, name):
    print(f"\nCreating repository '{name}'...")
    success, data = api_request(token, "POST", "/user/repos", {"name": name, "private": False})
    if success:
        return data['clone_url']
    print(f"Error creating repo: {data}")
    return None

def upload_folder(token):
    path = input("\nEnter full path to folder to upload: ").strip()
    if not os.path.isdir(path):
        print("Invalid folder path!")
        return

    repo_name = input("Enter name for new GitHub repository: ").strip()
    if not repo_name: return

    # 1. Create Repo
    clone_url = create_repo(token, repo_name)
    if not clone_url: return

    # 2. Prepare Git URL with token
    auth_url = clone_url.replace("https://", f"https://{token}@")

    # 3. Git Commands
    print("\nInitializing Git and pushing...")
    commands = [
        ["git", "init"],
        ["git", "config", "user.email", "simple@gitter.local"],
        ["git", "config", "user.name", "Simple Gitter"],
        ["git", "add", "."],
        ["git", "commit", "-m", "Initial upload via Simple Gitter"],
        ["git", "branch", "-M", "main"],
        ["git", "remote", "remove", "origin"], # Ignore error if doesn't exist
        ["git", "remote", "add", "origin", auth_url],
        ["git", "push", "-u", "origin", "main"]
    ]

    for cmd in commands:
        try:
            # Silence remote removal error
            subprocess.run(cmd, cwd=path, capture_output=True, check=False)
        except Exception as e:
            print(f"Git Error: {e}")

    # Explicitly run push with check to see output
    res = subprocess.run(["git", "push", "-u", "origin", "main"], cwd=path, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"\nSUCCESS! Uploaded to: {clone_url}")
    else:
        print(f"\nPush Failed:\n{res.stderr}")

def delete_repo(token):
    repos = get_repos(token)
    if not repos: return

    print("\n--- Your Repositories ---")
    for i, r in enumerate(repos):
        print(f"{i+1}. {r['name']}")
    
    try:
        choice = int(input("\nSelect Repo Number to DELETE: ")) - 1
        repo = repos[choice]
    except:
        print("Invalid selection")
        return

    repo_name = repo['name']
    owner = repo['owner']['login']

    print(f"\nWARNING: You are about to DELETE the repository '{owner}/{repo_name}'")
    print("This action CANNOT be undone.")
    confirm = input(f"Please type '{repo_name}' to confirm deletion: ").strip()

    if confirm != repo_name:
        print("Error: Name did not match. Deletion aborted.")
        return

    print(f"Deleting {repo_name}...")
    success, res = api_request(token, "DELETE", f"/repos/{owner}/{repo_name}")

    if success:
        print("\nRepository successfully deleted!")
    else:
        print(f"\nError deleting repository: {res}")

def main():
    print("--- SIMPLE GITTER ---")
    token = load_token()
    if not token:
        token = input("Enter GitHub Personal Access Token: ").strip()
        save_token(token)
    
    while True:
        print("\n1. Upload a Folder (New Repo)")
        print("2. DELETE an Entire Repository")
        print("3. Exit")
        
        choice = input("\nChoose option: ")
        
        if choice == '1':
            upload_folder(token)
        elif choice == '2':
            delete_repo(token)
        elif choice == '3':
            sys.exit()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
