import json
import os
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

USERS_FILE = "users.json"
ENTRIES_FILE = "entries.json"

SECRET_QUESTIONS = [
    "What is your mother's maiden name?",
    "What was the name of your first pet?",
    "What was the make and model of your first car?",
    "What is your favorite book?",
    "What city were you born in?",
]


def load_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_users():
    return load_json(USERS_FILE, {})


def save_users(users):
    save_json(USERS_FILE, users)


def get_user_entries(username):
    data = load_json(ENTRIES_FILE, {})
    return data.get(username, [])


def add_user_entry(username, title, body):
    data = load_json(ENTRIES_FILE, {})
    data.setdefault(username, []).append({"title": title, "body": body})
    save_json(ENTRIES_FILE, data)


def open_entry_window(parent, title, body):
    entry_window = tk.Toplevel(parent)
    entry_window.geometry("500x700")
    entry_window.title(title)

    title_label = tk.Label(entry_window, text=title, font=("Arial", 20))
    title_label.pack(pady=10, padx=10)

    body_text = tk.Text(entry_window, font=("Arial", 16), wrap="word")
    body_text.insert(tk.END, body)
    body_text.pack(fill="both", expand=True, pady=10, padx=10)

    close_button = tk.Button(
        entry_window,
        text="Close",
        font=("Arial", 16),
        command=entry_window.destroy,
    )
    close_button.pack(pady=10, padx=10)


def open_add_entry_window(parent, on_save):
    add_win = tk.Toplevel(parent)
    add_win.geometry("500x700")
    add_win.title("Add Entry")

    body_box = tk.Text(add_win, font=("Arial", 16), wrap="word")
    body_box.pack(fill="both", expand=True, pady=10, padx=10)

    def save_function():
        title = simpledialog.askstring(
            "Input",
            "Enter the title of your entry:",
            parent=add_win,
        )
        if title is None:
            return
        clean_title = title.strip() or "Untitled"
        body = body_box.get("1.0", tk.END).strip()
        on_save(clean_title, body)
        add_win.destroy()

    tk.Button(
        add_win,
        text="Save",
        font=("Arial", 16),
        command=save_function,
    ).pack(pady=6, padx=10)

    tk.Button(
        add_win,
        text="Cancel",
        font=("Arial", 16),
        command=add_win.destroy,
    ).pack(pady=(0, 12), padx=10)


def open_home_window(sign_in_root, current_user, on_logout):
    home_win = tk.Toplevel(sign_in_root)
    home_win.geometry("500x700")
    home_win.title(f"Home - {current_user}")

    top = tk.Frame(home_win)
    top.pack(pady=10, padx=10, fill="x")

    search = tk.Entry(top, font=("Arial", 16))
    search.pack(side="left", fill="x", expand=True, padx=(0, 8))

    entries_frame = tk.Frame(home_win)
    entries_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def render_entries(filter_text=""):
        for widget in entries_frame.winfo_children():
            widget.destroy()

        user_entries = get_user_entries(current_user)
        query = filter_text.strip().lower()

        if not user_entries:
            welcome_btn = tk.Button(
                entries_frame,
                text="Welcome!",
                width=20,
                height=2,
                font=("Arial", 16),
                command=lambda: open_entry_window(
                    home_win,
                    "Welcome!",
                    "Welcome to Dear Diary! Click '+' to write your first entry.",
                ),
            )
            welcome_btn.pack(pady=15)
            return

        for item in user_entries:
            title = item["title"]
            body = item["body"]
            if query and query not in title.lower() and query not in body.lower():
                continue

            btn = tk.Button(
                entries_frame,
                text=title,
                width=20,
                height=2,
                font=("Arial", 16),
                command=lambda t=title, b=body: open_entry_window(home_win, t, b),
            )
            btn.pack(pady=5)

    def on_entry_saved(title, body):
        add_user_entry(current_user, title, body)
        render_entries(search.get())

    add_btn = tk.Button(
        top,
        text="+",
        font=("Arial", 16),
        width=3,
        command=lambda: open_add_entry_window(home_win, on_entry_saved),
    )
    add_btn.pack(side="left")

    search.bind("<KeyRelease>", lambda event: render_entries(search.get()))

    def logout():
        home_win.destroy()
        on_logout()

    home_win.protocol("WM_DELETE_WINDOW", logout)

    tk.Button(
        home_win,
        text="Log Out",
        font=("Arial", 12),
        command=logout,
    ).pack(pady=8)

    render_entries()


def open_create_user_window(parent):
    win = tk.Toplevel(parent)
    win.title("Create New User")
    win.geometry("500x700")

    tk.Label(win, text="Enter your username:", font=("Arial", 16)).pack(pady=(12, 0))
    name_entry = tk.Entry(win, width=30, font=("Arial", 16))
    name_entry.pack(pady=5)

    tk.Label(win, text="Enter your password:", font=("Arial", 16)).pack(pady=(12, 0))
    pass_entry = tk.Entry(win, width=30, font=("Arial", 16), show="*")
    pass_entry.pack(pady=5)

    tk.Label(win, text="Re-enter your password:", font=("Arial", 16)).pack(pady=(12, 0))
    double_pass_entry = tk.Entry(win, width=30, font=("Arial", 16), show="*")
    double_pass_entry.pack(pady=5)

    secret_question = ttk.Combobox(
        win,
        values=SECRET_QUESTIONS,
        font=("Arial", 14),
        width=34,
        state="readonly",
    )
    secret_question.set("Select a question...")
    secret_question.pack(pady=10, padx=10)

    secret_question_entry = tk.Entry(win, width=30, font=("Arial", 16))
    secret_question_entry.pack(pady=5, padx=10)

    def submit_function():
        username = name_entry.get().strip()
        pw = pass_entry.get()
        pw2 = double_pass_entry.get()
        question = secret_question.get()
        answer = secret_question_entry.get().strip()

        if not username or not pw:
            messagebox.showwarning(
                "Missing info",
                "Username and password are required.",
                parent=win,
            )
            return
        if pw != pw2:
            messagebox.showerror("Mismatch", "Passwords do not match.", parent=win)
            return

        users = load_users()
        if username in users:
            messagebox.showerror(
                "Exists",
                "That username is already taken.",
                parent=win,
            )
            return

        users[username] = {
            "password": pw,
            "question": question,
            "answer": answer,
        }
        save_users(users)
        messagebox.showinfo("Account Created", "You can now sign in.", parent=win)
        win.destroy()

    tk.Button(
        win,
        text="Submit",
        font=("Arial", 16),
        command=submit_function,
    ).pack(pady=15, padx=10)


def main():
    root = tk.Tk()
    root.geometry("500x700")
    root.title("Sign In")

    tk.Label(root, text="Enter your username:", font=("Arial", 16)).pack(pady=(30, 5))
    user_entry = tk.Entry(root, width=30, font=("Arial", 16))
    user_entry.pack()

    tk.Label(root, text="Enter your password:", font=("Arial", 16)).pack(pady=(15, 5))
    pass_entry = tk.Entry(root, width=30, font=("Arial", 16), show="*")
    pass_entry.pack()

    def restore_sign_in():
        user_entry.delete(0, tk.END)
        pass_entry.delete(0, tk.END)
        root.deiconify()

    def sign_in():
        username = user_entry.get().strip()
        pw = pass_entry.get()
        users = load_users()

        if username not in users or users[username]["password"] != pw:
            messagebox.showerror(
                "Sign In Failed",
                "Invalid username or password.",
                parent=root,
            )
            return

        root.withdraw()
        open_home_window(root, username, restore_sign_in)

    tk.Button(
        root,
        text="Sign In",
        font=("Arial", 16),
        command=sign_in,
    ).pack(pady=(20, 10))

    tk.Button(
        root,
        text="Create New User",
        font=("Arial", 16),
        command=lambda: open_create_user_window(root),
    ).pack()

    root.mainloop()


if __name__ == "__main__":
    main()