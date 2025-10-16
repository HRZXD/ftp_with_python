import requests
import os
import sys
import tkinter as tk
from tkinter import filedialog

# ====== CONFIG ======
SERVER_IP = "192.168.1.10"   # <-- change to your server's LAN IP
PORT = 5000
BASE_URL = f"http://{SERVER_IP}:{PORT}"
# ====================

def human_size(n):
    """Convert bytes to human-readable file size"""
    for unit in ['B','KB','MB','GB','TB']:
        if n < 1024.0:
            return f"{n:.1f} {unit}"
        n /= 1024.0
    return f"{n:.1f} PB"

def list_files():
    """List files on server"""
    try:
        r = requests.get(f"{BASE_URL}/files", timeout=5)
        r.raise_for_status()
        files = r.json()
        if not files:
            print("No files on server.")
            return
        print("\nFiles on server:")
        for f in files:
            print(f" - {f['name']}  ({human_size(f['size'])})")
        print()
    except Exception as e:
        print(f"Error listing files: {e}")

def upload_files(selected_files):
    """Upload selected files"""
    if not selected_files:
        print("No files selected to upload.")
        return

    print(f"Uploading {len(selected_files)} file(s):")
    for file_path in selected_files:
        filename = os.path.basename(file_path)
        try:
            with open(file_path, "rb") as f:
                files = {"file": (filename, f)}
                r = requests.post(f"{BASE_URL}/upload", files=files, timeout=30)
            if r.status_code == 200:
                data = r.json()
                print(f"Uploaded: {data.get('uploaded', filename)}")
            else:
                print(f"Upload failed: {r.status_code} {r.text}")
        except Exception as e:
            print(f"Error uploading {filename}: {e}")

def browse_files():
    """Open a file dialog for file selection (multiple files allowed)"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    file_paths = filedialog.askopenfilenames(title="Select Files to Upload", 
                                              filetypes=(("All files", "*.*"),))  # Can filter file types here
    return file_paths

def print_menu():
    """Print the available commands"""
    print("\nCommands:")
    print("  list                    - List files on the server")
    print("  upload                  - Upload selected files (GUI-based file selection)")
    print("  exit                    - Quit")

def main():
    """Main entry point for client"""
    print(f"Connecting to {BASE_URL}")
    print_menu()

    while True:
        try:
            cmd = input("\nftp> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if not cmd:
            continue

        parts = cmd.split()
        op = parts[0].lower()

        if op == "list":
            list_files()

        elif op == "upload":
            print("Select the files to upload:")
            selected_files = browse_files()  # Open file selection dialog
            if selected_files:
                upload_files(selected_files)
            else:
                print("No files selected. Upload cancelled.")

        elif op == "exit" or op == "quit":
            print("Bye.")
            break

        else:
            print("Unknown command.")
            print_menu()

if __name__ == "__main__":
    main()
