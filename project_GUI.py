import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

FILE_NAME = "cities.txt"

# -------------------- Helper Functions --------------------

def read_all_records():
    try:
        with open(FILE_NAME, "r") as file:
            records = [line.strip() for line in file if line.strip()]
        return records
    except FileNotFoundError:
        return []
    except:
        return []

def write_all_records(records):
    try:
        with open(FILE_NAME, "w") as file:
            for record in records:
                file.write(record + "\n")
    except:
        messagebox.showerror("Error", "Could not write records to file.")

def create_record(new_record):
    try:
        with open(FILE_NAME, "a") as file:
            file.write(new_record + "\n")
    except:
        messagebox.showerror("Error", "Could not add new record.")

def update_record(index, new_value):
    records = read_all_records()
    if 0 <= index < len(records):
        records[index] = new_value
        write_all_records(records)
        messagebox.showinfo("Success", "Record updated successfully!")
    else:
        messagebox.showerror("Error", "Invalid record selected!")

def delete_record(index):
    records = read_all_records()
    if 0 <= index < len(records):
        records.pop(index)
        write_all_records(records)
        messagebox.showinfo("Success", "Record deleted successfully!")
    else:
        messagebox.showerror("Error", "Invalid record selected!")

# -------------------- GUI Functions --------------------

def refresh_list():
    listbox.delete(0, tk.END)
    records = read_all_records()
    for city in records:
        listbox.insert(tk.END, city)

def add_record():
    city = entry_city.get().strip()
    if city:
        create_record(city)
        entry_city.delete(0, tk.END)
        refresh_list()
    else:
        messagebox.showwarning("Warning", "City name cannot be empty!")

def update_selected():
    try:
        selected_index = listbox.curselection()[0]
        old_value = listbox.get(selected_index)
        new_value = simpledialog.askstring("Update Record", f"Enter new name for '{old_value}':")
        if new_value and new_value.strip():
            update_record(selected_index, new_value.strip())
            refresh_list()
        else:
            messagebox.showwarning("Warning", "New value cannot be empty!")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a record to update!")

def delete_selected():
    try:
        selected_index = listbox.curselection()[0]
        city_name = listbox.get(selected_index)
        confirm = messagebox.askyesno("Confirm Delete", f"Delete '{city_name}'?")
        if confirm:
            delete_record(selected_index)
            refresh_list()
    except IndexError:
        messagebox.showwarning("Warning", "Please select a record to delete!")

def exit_app():
    root.destroy()

# -------------------- GUI Layout --------------------

root = tk.Tk()
root.title("City Records Manager")
root.geometry("500x400")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="City Records Manager", font=("Helvetica", 16, "bold"), bg="#f0f0f0", fg="#2c3e50")
title_label.pack(pady=10)

frame_input = tk.Frame(root, bg="#f0f0f0")
frame_input.pack(pady=10)

entry_city = tk.Entry(frame_input, font=("Helvetica", 12), width=25)
entry_city.grid(row=0, column=0, padx=10)

btn_add = tk.Button(frame_input, text="Add City", command=add_record, bg="#27ae60", fg="white", font=("Helvetica", 10, "bold"), relief="flat", padx=10, pady=5)
btn_add.grid(row=0, column=1)

frame_list = tk.Frame(root, bg="#f0f0f0")
frame_list.pack(pady=10, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frame_list)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(frame_list, font=("Helvetica", 12), yscrollcommand=scrollbar.set, selectmode=tk.SINGLE)
listbox.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
scrollbar.config(command=listbox.yview)

frame_buttons = tk.Frame(root, bg="#f0f0f0")
frame_buttons.pack(pady=10)

btn_update = tk.Button(frame_buttons, text="Update", command=update_selected, bg="#2980b9", fg="white", font=("Helvetica", 10, "bold"), relief="flat", padx=10, pady=5)
btn_update.grid(row=0, column=0, padx=10)

btn_delete = tk.Button(frame_buttons, text="Delete", command=delete_selected, bg="#c0392b", fg="white", font=("Helvetica", 10, "bold"), relief="flat", padx=10, pady=5)
btn_delete.grid(row=0, column=1, padx=10)

btn_exit = tk.Button(frame_buttons, text="Exit", command=exit_app, bg="#7f8c8d", fg="white", font=("Helvetica", 10, "bold"), relief="flat", padx=10, pady=5)
btn_exit.grid(row=0, column=2, padx=10)

refresh_list()

root.mainloop()
