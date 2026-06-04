import tkinter as tk

# Add task
def add_task():
    task = entry.get()
    listbox.insert(tk.END, task)
    entry.delete(0, tk.END)

# Delete selected task
def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)

# Clear all tasks
def clear_tasks():
    listbox.delete(0, tk.END)

# Window
root = tk.Tk()
root.title("To-Do List")
root.geometry("300x400")

# Entry box
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# Add button
add_btn = tk.Button(root, text="Add Task", command=add_task)
add_btn.pack()

# Task list
listbox = tk.Listbox(root, width=35, height=12)
listbox.pack(pady=10)

# Delete button
delete_btn = tk.Button(root, text="Delete Task", command=delete_task)
delete_btn.pack()

# Clear button
clear_btn = tk.Button(root, text="Clear All", command=clear_tasks)
clear_btn.pack(pady=5)

root.mainloop()