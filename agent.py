import tkinter as tk
from tkinter import messagebox
import time
import threading

tasks = []

# Function to add task
def add_task():
    task = task_entry.get()
    task_time = time_entry.get()

    if task and task_time:
        tasks.append({"task": task, "time": task_time})
        listbox.insert(tk.END, f"{task} at {task_time}")
        task_entry.delete(0, tk.END)
        time_entry.delete(0, tk.END)

# Agent function (runs in background)
def reminder_agent():
    while True:
        current_time = time.strftime("%H:%M")

        for t in tasks:
            if t["time"] == current_time:
                messagebox.showinfo("Reminder", f"⏰ {t['task']}")
                tasks.remove(t)

        time.sleep(30)  # check every 30 seconds

# GUI setup
root = tk.Tk()
root.title("Task Reminder Agent")
root.geometry("400x400")

tk.Label(root, text="Enter Task").pack()
task_entry = tk.Entry(root)
task_entry.pack()

tk.Label(root, text="Enter Time (HH:MM)").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack(pady=10)

listbox = tk.Listbox(root)
listbox.pack(fill=tk.BOTH, expand=True)

# Start agent thread
threading.Thread(target=reminder_agent, daemon=True).start()

root.mainloop()