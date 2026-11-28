import tkinter as tk
from datetime import datetime

LOG_FILE = "keylog.txt"

def log_key(event):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if event.keysym == "space":
        key = "[SPACE]"
    elif event.keysym == "Return":
        key = "[ENTER]"
    elif event.keysym == "BackSpace":
        key = "[BACKSPACE]"
    elif event.keysym == "Tab":
        key = "[TAB]"
    elif len(event.char) == 1:
        key = event.char
    else:
        key = f"[{event.keysym}]"

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} : {key}\n")

    status.config(text=f"Recorded: {key}")

def stop_logger():
    root.destroy()

root = tk.Tk()
root.title("Keyboard Logger")
root.geometry("400x250")

heading = tk.Label(
    root,
    text="Keyboard Logger",
    font=("Arial", 18, "bold")
)
heading.pack(pady=15)

info = tk.Label(
    root,
    text="Type below to record your keystrokes."
)
info.pack(pady=5)

text_box = tk.Text(root, height=5, width=40)
text_box.pack(pady=10)

text_box.bind("<KeyPress>", log_key)

status = tk.Label(root, text="Logger is active")
status.pack(pady=5)

stop_button = tk.Button(
    root,
    text="Stop Logger",
    command=stop_logger
)
stop_button.pack(pady=10)

root.mainloop()