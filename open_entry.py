import tkinter as tk

def opening(title, body):
    entry_window = tk.Toplevel()
    entry_window.geometry("500x700")
    entry_window.title(title)

    title_label = tk.Label(entry_window, text=title, font=('Arial', 20))
    title_label.pack(pady=10, padx=10)

    body_text = tk.Text(entry_window, font=('Arial', 16))
    body_text.insert(tk.END, body)
    body_text.pack(pady=10, padx=10)

    close_button = tk.Button(entry_window, text="Close", font=('Arial', 16), command=entry_window.destroy)
    close_button.pack(pady=10, padx=10)