#this function will add a new entry to the home screen
import tkinter as tk
from tkinter import simpledialog

def addEntry(parent, on_save):
    root = tk.Tk()
    root.geometry("500x700")
    root.title("Add Entry")
    
    body_box = tk.Text(root, font = ('Arial', 16))
    body_box.pack(pady = 10, padx = 10)
    
    def save_function():
        title = tk.simpledialog.askstring("Input", "Enter the title of your entry:")
        body = body_box.get("1.0", tk.END)#get the text from the textbox
        on_save(title, body) #call the on_save function with the title and body as arguments
        root.destroy()
    
    save = tk.Button(root, text = "Save", font = ('Arial', 16), command = save_function).pack(pady = 10, padx = 10)
    cancel = tk.Button(root, text = "Cancel", font = ('Arial', 16), command = root.destroy).pack(pady = 10, padx = 10)
    
    