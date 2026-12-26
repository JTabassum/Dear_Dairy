import tkinter as tk
from tkinter import messagebox
from new_user import create_new
from user_store import load_users
from home import open_home

root = tk.Tk()
root.geometry("500x700")
root.title("Sign In")

tk.Label(root, text="Enter your username:", font=('Arial', 16)).pack(pady=(20, 5))
entry = tk.Entry(root, width=30, font=('Arial', 16))
entry.pack()

tk.Label(root, text="Enter your password:", font=('Arial', 16)).pack(pady=(15, 5))
pass_entry = tk.Entry(root, width=30, font=('Arial', 16), show="*")
pass_entry.pack()

def sign_in():
    username = entry.get().strip()
    pw = pass_entry.get()
    users = load_users()

    if username not in users or users[username]["password"] != pw:
        messagebox.showerror("Sign In Failed", "Invalid username or password.", parent=root)
        return

    root.withdraw()  # hides sign-in window while Home is open
    open_home(username, on_logout=lambda: (entry.delete(0, tk.END), pass_entry.delete(0, tk.END), root.deiconify()))

def creating_new_user():
    create_new(root)

tk.Button(root, text="Sign In", font=('Arial', 16), command=sign_in).pack(pady=15)
tk.Button(root, text="Create New User", font=('Arial', 16), command=creating_new_user).pack()

root.mainloop()