import tkinter as tk
from tkinter import messagebox
import subprocess
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def run_script(script_name):
    script_path = os.path.join(BASE_DIR, script_name)
    try:
        # Opens each tool in its own terminal window
        subprocess.Popen(f"start cmd /k python {script_path}", shell=True)
    except Exception as e:
        messagebox.showerror("Error", f"Could not launch {script_name}: {e}")

root = tk.Tk()
root.title("SOT - Security Operations Terminal")
root.geometry("400x350")
root.configure(bg='#1e1e1e')

label = tk.Label(root, text="--- SECURITY OPERATIONS TERMINAL ---", bg='#1e1e1e', fg='#ffffff', font=('Consolas', 12))
label.pack(pady=20)

tk.Button(root, text="1. Run Network Port Scanner", command=lambda: run_script("port_scanner_revised.py"), width=30).pack(pady=5)
tk.Button(root, text="2. Analyze Security Logs", command=lambda: run_script("log_parser.py"), width=30).pack(pady=5)
tk.Button(root, text="3. Forensic Integrity Monitor", command=lambda: run_script("monitor.py"), width=30).pack(pady=5)

root.mainloop()