import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import os

FILE_NAME = "tasks.txt"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                task_data = line.strip().split(" | ")
                if len(task_data) == 3:
                    task, deadline, priority = task_data
                    add_task_to_listbox(task, deadline, priority, save=False)

# Save tasks to file
def save_tasks():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for i in range(tasks_listbox.size()):
            file.write(tasks_listbox.get(i) + "\n")

# Add task to listbox with color
def add_task_to_listbox(task, deadline, priority, save=True):
    task_display = f"{task} | {deadline} | {priority}"
    tasks_listbox.insert(tk.END, task_display)

    # Color coding
    index = tasks_listbox.size() - 1
    if priority == "High":
        tasks_listbox.itemconfig(index, {'fg': 'red'})
    elif priority == "Medium":
        tasks_listbox.itemconfig(index, {'fg': 'orange'})
    else:
        tasks_listbox.itemconfig(index, {'fg': 'green'})

    if save:
        save_tasks()

# Add new task
def add_task():
    task = task_entry.get().strip()
    deadline = deadline_entry.get().strip()
    priority = priority_var.get()

    if task and deadline:
        add_task_to_listbox(task, deadline, priority)
        task_entry.delete(0, tk.END)
        deadline_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter both task and deadline!")

# Delete selected task
def delete_task():
    selected = tasks_listbox.curselection()
    if selected:
        tasks_listbox.delete(selected)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Please select a task to delete!")

# Mark as done
def mark_done():
    selected = tasks_listbox.curselection()
    if selected:
        task_text = tasks_listbox.get(selected)
        if not task_text.startswith("✔ "):
            tasks_listbox.delete(selected)
            tasks_listbox.insert(selected, "✔ " + task_text)
            save_tasks()
    else:
        messagebox.showwarning("Warning", "Please select a task to mark as done!")

# Update task
def update_task():
    selected = tasks_listbox.curselection()
    if selected:
        new_task = task_entry.get().strip()
        new_deadline = deadline_entry.get().strip()
        new_priority = priority_var.get()

        if new_task and new_deadline:
            tasks_listbox.delete(selected)
            add_task_to_listbox(new_task, new_deadline, new_priority)
            task_entry.delete(0, tk.END)
            deadline_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter both task and deadline!")
    else:
        messagebox.showwarning("Warning", "Please select a task to update!")

# GUI Setup
root = tk.Tk()
root.title("Advanced To-Do List")
root.geometry("500x550")
root.config(bg="#f0f0f0")

# Task Entry
tk.Label(root, text="Task:", bg="#f0f0f0", font=("Arial", 12)).pack()
task_entry = tk.Entry(root, font=("Arial", 14), width=40)
task_entry.pack(pady=5)

# Deadline Entry
tk.Label(root, text="Deadline (DD/MM/YYYY):", bg="#f0f0f0", font=("Arial", 12)).pack()
deadline_entry = tk.Entry(root, font=("Arial", 14), width=40)
deadline_entry.pack(pady=5)

# Priority Dropdown
tk.Label(root, text="Priority:", bg="#f0f0f0", font=("Arial", 12)).pack()
priority_var = tk.StringVar(value="Medium")
priority_menu = ttk.Combobox(root, textvariable=priority_var, values=["High", "Medium", "Low"], state="readonly", font=("Arial", 12))
priority_menu.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Task", command=add_task, width=12, bg="#4CAF50", fg="white").grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update Task", command=update_task, width=12, bg="#2196F3", fg="white").grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Mark Done", command=mark_done, width=12, bg="#FFC107", fg="black").grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Delete Task", command=delete_task, width=12, bg="#F44336", fg="white").grid(row=0, column=3, padx=5)

# Listbox
tasks_listbox = tk.Listbox(root, font=("Arial", 12), height=15, selectbackground="#a6a6a6")
tasks_listbox.pack(pady=10, fill=tk.BOTH, expand=True)

# Load existing tasks
load_tasks()

root.mainloop()
