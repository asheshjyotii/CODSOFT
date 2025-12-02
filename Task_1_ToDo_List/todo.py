import tkinter as tk
from tkinter import messagebox


class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - To-Do List")
        self.root.geometry("420x500")
        self.root.config(bg="#1e1e1e")

        # Title Label
        title = tk.Label(
            root, text="TO-DO LIST", font=("Arial", 20, "bold"),
            fg="#00eaff", bg="#1e1e1e"
        )
        title.pack(pady=10)

        # Task entry
        self.task_entry = tk.Entry(
            root, font=("Arial", 14), bg="#2e2e2e", fg="white", borderwidth=0,
            insertbackground="white"
        )
        self.task_entry.pack(ipady=8, padx=20, fill=tk.X)

        # Add button
        add_btn = tk.Button(
            root, text="Add Task", command=self.add_task,
            bg="#00eaff", fg="black", font=("Arial", 12, "bold")
        )
        add_btn.pack(pady=10)

        # Tasks listbox
        self.listbox = tk.Listbox(
            root, font=("Arial", 14), bg="#2e2e2e", fg="white",
            selectbackground="#00eaff", activestyle="none"
        )
        self.listbox.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        # Button Frame
        frame = tk.Frame(root, bg="#1e1e1e")
        frame.pack(pady=10)

        delete_btn = tk.Button(
            frame, text="Delete Selected Task", command=self.delete_task,
            bg="#ff4444", fg="white", font=("Arial", 12, "bold"), width=18
        )
        delete_btn.grid(row=0, column=0, padx=5)

        clear_btn = tk.Button(
            frame, text="Clear All", command=self.clear_tasks,
            bg="#ff9800", fg="white", font=("Arial", 12, "bold"), width=10
        )
        clear_btn.grid(row=0, column=1, padx=5)

    # -----------------------
    # Functions
    # -----------------------

    def add_task(self):
        task = self.task_entry.get()
        if task.strip() == "":
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return
        self.listbox.insert(tk.END, f"• {task}")
        self.task_entry.delete(0, tk.END)

    def delete_task(self):
        try:
            selected = self.listbox.curselection()
            if not selected:
                messagebox.showerror("Error", "No task selected!")
                return
            self.listbox.delete(selected)
        except:
            messagebox.showerror("Error", "Unable to delete task.")

    def clear_tasks(self):
        self.listbox.delete(0, tk.END)


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
