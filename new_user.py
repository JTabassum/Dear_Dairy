import tkinter as tk
from tkinter import messagebox, ttk
from user_store import load_users, save_users

def create_new(parent):
    win = tk.Toplevel(parent)
    win.title("Create New User")
    win.geometry("500x700")

    ask_for_name = tk.Label(win, text="Enter your username:", font=('Arial', 16))
    ask_for_name.pack(pady=(10, 0))
    name = tk.Entry(win, width=30, font=('Arial', 16))
    name.pack(pady=5)

    ask_for_pass = tk.Label(win, text="Enter your password:", font=('Arial', 16))
    ask_for_pass.pack(pady=(10, 0))
    pass_entry = tk.Entry(win, width=30, font=('Arial', 16), show="*")
    pass_entry.pack(pady=5)

    double_check_pass = tk.Label(win, text="Re-enter your password:", font=('Arial', 16))
    double_check_pass.pack(pady=(10, 0))
    double_pass_entry = tk.Entry(win, width=30, font=('Arial', 16), show="*")
    double_pass_entry.pack(pady=5)

    secret_question = ttk.Combobox(
        win,
        values=[
            "What is your mother's maiden name?",
            "What was the name of your first pet?",
            "What was the make and model of your first car?",
            "What is your favorite book?",
            "What city were you born in?",
        ],
        font=('Arial', 16),
    )
    secret_question.set("Select a question...")
    secret_question.pack(pady=10, padx=10)

    secret_question_entry = tk.Entry(win, width=30, font=('Arial', 16))
    secret_question_entry.pack(pady=5, padx=10)

    def submit_function():
        username = name.get().strip()
        pw = pass_entry.get()
        pw2 = double_pass_entry.get()
        question = secret_question.get()
        answer = secret_question_entry.get().strip()

        if not username or not pw:
            messagebox.showwarning("Missing info", "Username and password are required.", parent=win)
            return
        if pw != pw2:
            messagebox.showerror("Mismatch", "Passwords do not match.", parent=win)
            return

        users = load_users()
        if username in users:
            messagebox.showerror("Exists", "That username is already taken.", parent=win)
            return

        users[username] = {
            "password": pw,
            "question": question,
            "answer": answer,
        }
        save_users(users)
        win.destroy()

    submit = tk.Button(win, text="Submit", font=('Arial', 16), command=submit_function)
    submit.pack(pady=10, padx=10)