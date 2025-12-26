import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("CODSOFT - Calculator")
        self.root.geometry("360x500") 
        self.root.config(bg="#1e1e1e")

        self.expression = ""

        # Display box
        self.display = tk.Entry(
            root, font=("Arial", 24), bg="#2e2e2e", fg="white",
            borderwidth=0, justify="right", insertbackground="white"
        )
        self.display.pack(fill=tk.X, padx=20, pady=20, ipady=12)

        # Buttons layout
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
        ]

        for row in buttons:
            frame = tk.Frame(root, bg="#1e1e1e")
            frame.pack(expand=True, fill="both")

            for btn_text in row:
                button = tk.Button(
                    frame, text=btn_text, font=("Arial", 20, "bold"),
                    bg="#2e2e2e", fg="#00eaff", borderwidth=0,
                    activebackground="#00eaff", activeforeground="black",
                    command=lambda val=btn_text: self.on_button_click(val)
                )
                button.pack(side="left", expand=True, fill="both", padx=2, pady=2)

        # Clear button
        clear_btn = tk.Button(
            root, text="CLEAR", font=("Arial", 16, "bold"),
            bg="#ff4444", fg="white", borderwidth=0,
            command=self.clear_display
        )
        clear_btn.pack(fill="x", padx=20, pady=10)

    # --------------------------------
    # Button click function
    # --------------------------------
    def on_button_click(self, value):
        if value == "=":
            try:
                result = str(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)
                self.expression = result
            except:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
                self.expression = ""
        else:
            self.expression += value
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)

    def clear_display(self):
        self.expression = ""
        self.display.delete(0, tk.END)


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
