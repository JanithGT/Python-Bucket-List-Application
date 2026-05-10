import tkinter as tk
from tkinter import messagebox, ttk
import json
import os

root = tk.Tk()
root.title("Bucket List")
root.geometry("600x600")
root.configure(bg = "#62dce3")

book_bucket = 'book_bucket.json'
movie_bucket = 'movie_bucket.json'
project_bucket = 'project_bucket.json'

bucket_list = [book_bucket, movie_bucket, project_bucket]

bucket_file = book_bucket

def hide():
    if item_listbox.winfo_viewable():
        item_listbox.pack_forget

def choose_bucket(*args):
    global bucket_file
    bucket_category = bucket_var.get()
    if bucket_category == 'Book Bucket':
        bucket_file = book_bucket
    elif bucket_category == 'Movie Bucket':
        bucket_file = movie_bucket
    elif bucket_category == 'Project Bucket':
        bucket_file = project_bucket
    else:
        bucket_file = 'Unknown Bucket';
    if bucket_file in bucket_list:
        if not os.path.exists(bucket_file):
            with open(bucket_file, 'w') as file:
                json.dump([], file)

    display_list()

# Reading file
def load_bucket():
    global bucket_file
    with open(bucket_file, 'r') as file:
        return json.load(file)

def save_item(items):
    global bucket_file
    with open(bucket_file, 'w') as file:
        json.dump(items, file, indent = 2)

def display_list():
    global bucket_file
    items = load_bucket()
    item_listbox.delete(0, tk.END)
    for idx, item in enumerate(items, start = 1):
        item_line = f"{idx}. {item['Item']} - {item['Status']}"
        item_listbox.insert(tk.END, item_line)

def add_item():
    global bucket_file
    item_name = item_entry.get()
    if item_name:
        items = load_bucket()
        items.append({"Item": item_name, "Status": "Incomplete"})
        save_item(items)
        item_entry.delete(0, tk.END)
        display_list()
    else:
        messagebox.showerror("Error", "You can't add empty item")

def update_item():
    global bucket_file
    items = load_bucket()
    selected = item_listbox.curselection()
    if selected:
        for item in items:
            if item == items[selected[0]]:
                items[selected[0]] = {"Item": item['Item'] , "Status": "Completed"}
        save_item(items)
        display_list()

def delete_item():
    global bucket_file
    items = load_bucket()
    selected = item_listbox.curselection()
    if selected:
        item_listbox.delete(selected[0])
        items.pop(selected[0])
        save_item(items)
        display_list()
    else:
        messagebox.showerror("Error", "Select a task to delete")

def clear():
    global bucket_file
    response = messagebox.askyesno("Warning", "Do you want to clear the bucket?")
    if response:
        with open(bucket_file, 'w') as file:
            json.dump([], file)
        item_listbox.delete(0, tk.END)


title_label = tk.Label(root, text = "Bucket List", font = ("Helvetica", 17, "bold"), bg = "#62dce3", fg = "#f24992")
title_label.pack(pady = 20)

# First Frame
first_frame = tk.Frame(root, bg = "#30f069")
first_frame.pack(pady = 10)

bucket_var = tk.StringVar(value = "Book Bucket")
bucket_dropdown = ttk.Combobox(first_frame, textvariable = bucket_var, values = ["Book Bucket", "Movie Bucket", "Project Bucket"])
bucket_dropdown.grid(row = 0, column = 0, padx = 10, pady = 10)

bucket_var.trace('w', choose_bucket)

entry_label = tk.Label(first_frame, text = "Enter Item:", bg = "#30f069")
entry_label.grid(row = 1, column = 0, padx = 5, pady = 5)

item_entry = tk.Entry(first_frame)
item_entry.grid(row = 2, column = 0, padx = 5, pady = 5)

# Button Frame
button_frame = tk.Frame(root, bg = "#e8763c")
button_frame.pack(pady = 10)

add_button = tk.Button(button_frame, text = "Add", command = add_item, bg = "#92ed4c")
add_button.grid(row = 0, column = 0, padx = 5, pady = 5)

update_button = tk.Button(button_frame, text = "Update", command = update_item, bg = "#4cb2ed")
update_button.grid(row = 0, column = 1, padx = 5, pady = 5)

delete_button = tk.Button(button_frame, text = "Delete", command = delete_item, bg = "#ed514c")
delete_button.grid(row = 0, column = 2, padx = 5, pady = 5)

clear_button = tk.Button(button_frame, text = "clear", command = clear, bg = "#8a8a8a")
clear_button.grid(row = 0, column = 3, padx = 5, pady = 5)

item_listbox = tk.Listbox(root, width =70, height = 20, bg = "#ddbceb")
item_listbox.pack(pady = 10)

display_list()

# Run Application
root.mainloop()