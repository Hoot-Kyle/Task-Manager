import tkinter as tk
import json

TASKS_FILE = 'tasks.json'

# Load tasks from JSON file
def load_tasks():
    try:
        with open(TASKS_FILE, 'r') as f:
            tasks = json.load(f)
            for task in tasks:
                task_listbox.insert(tk.END, task)
    except FileNotFoundError:
        pass  

# Save tasks to JSON file
def save_tasks():
    tasks = task_listbox.get(0, tk.END)  # Get all items from listbox
    with open(TASKS_FILE, 'w') as f:
        json.dump(list(tasks), f, indent=2)

# Add function
def add_task():
    task = task_entry.get().strip()
    if task:
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)

# Delete function
def delete_task():
    selected = task_listbox.curselection()
    if selected:
        task_listbox.delete(selected[0])

# Save and close
def on_closing():
    save_tasks()
    root.destroy()

# Window
root = tk.Tk()
root.title("Kyle's Task Manager")
root.geometry("400x300")

# Input
task_entry = tk.Entry(root, width=40)
task_entry.pack(pady = 10)

# Buttons
add_button = tk.Button(root, text = "Add Task", command = add_task)
add_button.pack()

delete_button = tk.Button(root, text = "Delete Task", command= delete_task)
delete_button.pack(pady = 5)

# List of Tasks
task_listbox = tk.Listbox(root, width = 50, height = 10, selectbackground = "yellow", selectforeground = "black")
task_listbox.pack(pady = 10)

# Load tasks when app starts
load_tasks()

# Save tasks when window closes
root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()
