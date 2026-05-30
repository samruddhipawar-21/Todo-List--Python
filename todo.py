import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("600x400")
root.config(bg="#7ec8e3")  # light blue background

# Functions
def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def remove_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Select a task!")

def delete_all():
    confirm = messagebox.askyesno("Confirm", "Delete all tasks?")
    if confirm:
        listbox.delete(0, tk.END)

def exit_app():
    root.destroy()

# Title
title = tk.Label(root, text="TO-DO-LIST", font=("Arial", 16, "bold"),
                 bg="#7ec8e3", fg="orange")
title.pack(pady=5)

# Entry label
label = tk.Label(root, text="Enter the Task Title:",
                 font=("Arial", 12, "bold"),
                 bg="#7ec8e3", fg="orange")
label.pack()

# Entry box
entry = tk.Entry(root, font=("Arial", 12), width=40)
entry.pack(pady=5)

# Buttons frame
btn_frame = tk.Frame(root, bg="#7ec8e3")
btn_frame.pack(pady=10)

# Buttons
add_btn = tk.Button(btn_frame, text="Add", width=12,
                    bg="#d4a017", fg="black", command=add_task)
add_btn.grid(row=0, column=0, padx=10)

remove_btn = tk.Button(btn_frame, text="Remove", width=12,
                       bg="#d4a017", fg="black", command=remove_task)
remove_btn.grid(row=0, column=1, padx=10)

delete_btn = tk.Button(btn_frame, text="Delete All", width=12,
                       bg="#d4a017", fg="black", command=delete_all)
delete_btn.grid(row=0, column=2, padx=10)

# Listbox
listbox = tk.Listbox(root, width=50, height=10, font=("Arial", 11))
listbox.pack(pady=10)

# Exit button
exit_btn = tk.Button(root, text="Exit / Close", width=40,
                     bg="#d4a017", fg="black", command=exit_app)
exit_btn.pack(pady=10)

# Run app
root.mainloop()