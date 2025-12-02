import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# File to store contacts
CONTACTS_FILE = "contacts.json"

# Load contacts from JSON
def load_contacts():
    global contacts
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as f:
            try:
                contacts = json.load(f)
            except json.JSONDecodeError:
                contacts = []
    else:
        contacts = []

# Save contacts to JSON
def save_contacts():
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# Refresh GUI list
def refresh_list():
    contact_list.delete(0, tk.END)
    for idx, contact in enumerate(contacts):
        contact_list.insert(tk.END, f"{idx+1}. {contact['name']} | {contact['phone']}")

# Clear input fields
def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    search_entry.delete(0, tk.END)

# Load selected contact into entries
def load_contact(event):
    selected = contact_list.curselection()
    if selected:
        index = selected[0]
        contact = contacts[index]
        name_entry.delete(0, tk.END); name_entry.insert(0, contact['name'])
        phone_entry.delete(0, tk.END); phone_entry.insert(0, contact['phone'])
        email_entry.delete(0, tk.END); email_entry.insert(0, contact['email'])
        address_entry.delete(0, tk.END); address_entry.insert(0, contact['address'])

# Add new contact
def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    if not name or not phone:
        messagebox.showwarning("Input Error", "Name and Phone are required!")
        return

    load_contacts()  # load latest contacts from file
    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    save_contacts()
    refresh_list()
    clear_entries()

# Update selected contact
def update_contact():
    selected = contact_list.curselection()
    if not selected:
        messagebox.showwarning("Selection Error", "Select a contact to update!")
        return
    index = selected[0]
    contacts[index] = {
        "name": name_entry.get().strip(),
        "phone": phone_entry.get().strip(),
        "email": email_entry.get().strip(),
        "address": address_entry.get().strip()
    }
    save_contacts()
    refresh_list()
    clear_entries()

# Delete selected contact
def delete_contact():
    selected = contact_list.curselection()
    if not selected:
        messagebox.showwarning("Selection Error", "Select a contact to delete!")
        return
    index = selected[0]
    contacts.pop(index)
    save_contacts()
    refresh_list()
    clear_entries()

# Search contacts
def search_contact():
    query = search_entry.get().strip().lower()
    contact_list.delete(0, tk.END)
    for idx, contact in enumerate(contacts):
        if query in contact["name"].lower() or query in contact["phone"]:
            contact_list.insert(tk.END, f"{idx+1}. {contact['name']} | {contact['phone']}")

# GUI Setup
root = tk.Tk()
root.title("Contact Book - Task 5")
root.geometry("600x500")

# Input Frame
input_frame = ttk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
name_entry = ttk.Entry(input_frame, width=30)
name_entry.grid(row=0, column=1, pady=5)

tk.Label(input_frame, text="Phone:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
phone_entry = ttk.Entry(input_frame, width=30)
phone_entry.grid(row=1, column=1, pady=5)

tk.Label(input_frame, text="Email:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
email_entry = ttk.Entry(input_frame, width=30)
email_entry.grid(row=2, column=1, pady=5)

tk.Label(input_frame, text="Address:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
address_entry = ttk.Entry(input_frame, width=30)
address_entry.grid(row=3, column=1, pady=5)

# Buttons Frame
button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

ttk.Button(button_frame, text="Add", width=12, command=add_contact).grid(row=0, column=0, padx=5)
ttk.Button(button_frame, text="Update", width=12, command=update_contact).grid(row=0, column=1, padx=5)
ttk.Button(button_frame, text="Delete", width=12, command=delete_contact).grid(row=0, column=2, padx=5)
ttk.Button(button_frame, text="Clear", width=12, command=clear_entries).grid(row=0, column=3, padx=5)

# Search Frame
search_frame = ttk.Frame(root)
search_frame.pack(pady=5)
tk.Label(search_frame, text="Search:").pack(side="left", padx=5)
search_entry = ttk.Entry(search_frame, width=30)
search_entry.pack(side="left", padx=5)
ttk.Button(search_frame, text="Search", command=search_contact).pack(side="left", padx=5)

# Contact List
contact_list = tk.Listbox(root, width=80, height=12)
contact_list.pack(pady=10)
contact_list.bind("<<ListboxSelect>>", load_contact)

# Load existing contacts at startup
load_contacts()
refresh_list()

root.mainloop()
