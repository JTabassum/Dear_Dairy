import tkinter as tk
from add import addEntry
from open_entry import opening
from entry_store import get_user_entries, add_user_entry

def open_home(current_user, on_logout=None):
    home_win = tk.Toplevel()
    home_win.geometry("500x700")
    home_win.title(f"Home - {current_user}")

    top = tk.Frame(home_win)
    top.pack(pady=10, padx=10, fill="x")

    search = tk.Entry(top, width=24, font=('Arial', 16))
    search.pack(side="left", padx=(0, 8))

    entries_frame = tk.Frame(home_win)
    entries_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def render_entries(filter_text=""):
        for widget in entries_frame.winfo_children():
            widget.destroy()

        user_entries = get_user_entries(current_user)
        query = filter_text.strip().lower()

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
                font=('Arial', 16),
                command=lambda t=title, b=body: opening(t, b),
            )
            btn.pack(pady=5)

    def on_entry_saved(title, body):
        add_user_entry(current_user, title, body)
        render_entries(search.get())

    def clicked():
        addEntry(home_win, on_entry_saved)

    add = tk.Button(top, text="+", font=('Arial', 16), command=clicked)
    add.pack(side="left")

    search.bind("<KeyRelease>", lambda event: render_entries(search.get()))

    def logout():
        home_win.destroy()
        if on_logout:
            on_logout()

    tk.Button(home_win, text="Log Out", font=('Arial', 12), command=logout).pack(pady=8)

    render_entries()