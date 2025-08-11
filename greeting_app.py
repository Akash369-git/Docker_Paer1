import tkinter as tk
from tkinter import messagebox

def greet_user():
    name = name_entry.get()
    if name.strip():
        messagebox.showinfo("Greeting", f"Hello, {name}!")
    else:
        messagebox.showwarning("Input Error", "Please enter your name.")

# Create the main window
root = tk.Tk()
root.title("Greeting App")
root.geometry("300x200")
root.resizable(False, False)

# Create label
label = tk.Label(root, text="Enter your name:", font=("Arial", 12))
label.pack(pady=10)

# Create entry box
name_entry = tk.Entry(root, font=("Arial", 12))
name_entry.pack(pady=5)

# Create button
greet_button = tk.Button(root, text="Greet Me", font=("Arial", 12), command=greet_user)
greet_button.pack(pady=20)

# Run the app
root.mainloop()
