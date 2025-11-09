import tkinter as tk
from tkinter import messagebox

# Function to perform calculation
def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        operation = operation_var.get()

        if operation == "Add":
            result = num1 + num2
        elif operation == "Subtract":
            result = num1 - num2
        elif operation == "Multiply":
            result = num1 * num2
        elif operation == "Divide":
            if num2 != 0:
                result = num1 / num2
            else:
                messagebox.showerror("Error", "Division by zero is not allowed!")
                return
        else:
            messagebox.showerror("Error", "Please select an operation!")
            return

        label_result.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x300")
root.configure(bg="#e3f2fd")

# Title label
title_label = tk.Label(root, text="Simple Calculator", font=("Arial", 16, "bold"), bg="#e3f2fd")
title_label.pack(pady=10)

# Entry fields for numbers
tk.Label(root, text="Enter first number:", bg="#e3f2fd").pack()
entry_num1 = tk.Entry(root, width=20)
entry_num1.pack(pady=5)

tk.Label(root, text="Enter second number:", bg="#e3f2fd").pack()
entry_num2 = tk.Entry(root, width=20)
entry_num2.pack(pady=5)

# Operation selection
operation_var = tk.StringVar(value="Add")
tk.Label(root, text="Choose an operation:", bg="#e3f2fd").pack(pady=5)

operations = ["Add", "Subtract", "Multiply", "Divide"]
for op in operations:
    tk.Radiobutton(root, text=op, variable=operation_var, value=op, bg="#e3f2fd").pack(anchor="w", padx=60)

# Calculate button
tk.Button(root, text="Calculate", command=calculate, bg="#64b5f6", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

# Result label
label_result = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"), bg="#e3f2fd")
label_result.pack(pady=10)

# Run the application
root.mainloop()
