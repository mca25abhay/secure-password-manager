import tkinter as tk
from tkinter import messagebox
import secrets
import string

from auth import set_master_password, verify_master_password, master_exists
from vault import add_entry, view_entry, delete_entry, get_all_websites


# ---------------- FUNCTIONS ---------------- #

def authenticate():
    password = entry_password.get().strip()

    if not password:
        messagebox.showerror("Error", "Password cannot be empty.")
        return

    if not master_exists():
        set_master_password(password)
        messagebox.showinfo("Success", "Master password created!")
        open_main_window()
    else:
        if verify_master_password(password):
            open_main_window()
        else:
            messagebox.showerror("Error", "Incorrect password")


def open_main_window():
    login_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)
    refresh_list()


def add_password():
    website = entry_website.get().strip()
    username = entry_username.get().strip()
    password = entry_pass.get().strip()

    if not website or not username or not password:
        messagebox.showerror("Error", "All fields are required.")
        return

    add_entry(website, username, password)
    messagebox.showinfo("Success", "Password saved successfully.")
    clear_fields()
    refresh_list()


def view_password():
    website = entry_website.get().strip()

    result = view_entry(website)

    if result:
        messagebox.showinfo(
            "Details",
            f"Username: {result[0]}\nPassword: {result[1]}"
        )
    else:
        messagebox.showerror("Error", "Website not found.")


def delete_password():
    website = entry_website.get().strip()

    if delete_entry(website):
        messagebox.showinfo("Success", "Entry deleted.")
        clear_fields()
        refresh_list()
    else:
        messagebox.showerror("Error", "Website not found.")


def generate_password():
    length = 16
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))

    entry_pass.delete(0, tk.END)
    entry_pass.insert(0, password)


def toggle_password():
    if entry_pass.cget("show") == "*":
        entry_pass.config(show="")
        toggle_btn.config(text="Hide")
    else:
        entry_pass.config(show="*")
        toggle_btn.config(text="Show")


def clear_fields():
    entry_website.delete(0, tk.END)
    entry_username.delete(0, tk.END)
    entry_pass.delete(0, tk.END)


def refresh_list():
    website_listbox.delete(0, tk.END)
    websites = get_all_websites()
    for site in websites:
        website_listbox.insert(tk.END, site)


def on_select(event):
    selection = website_listbox.curselection()
    if selection:
        selected_site = website_listbox.get(selection[0])
        entry_website.delete(0, tk.END)
        entry_website.insert(0, selected_site)


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Secure Password Manager")
root.geometry("700x400")
root.resizable(False, False)
root.configure(bg="#f4f6f9")


# ---------------- LOGIN FRAME ---------------- #

login_frame = tk.Frame(root, bg="#f4f6f9", padx=20, pady=20)
login_frame.pack(fill="both", expand=True)

tk.Label(
    login_frame,
    text="Secure Password Manager",
    font=("Arial", 16, "bold"),
    bg="#f4f6f9"
).pack(pady=20)

tk.Label(login_frame, text="Master Password:", bg="#f4f6f9").pack()
entry_password = tk.Entry(login_frame, show="*", width=25)
entry_password.pack(pady=10)

tk.Button(login_frame, text="Login", width=18,
          command=authenticate).pack(pady=15)


# ---------------- MAIN FRAME ---------------- #

main_frame = tk.Frame(root, bg="#f4f6f9", padx=20, pady=20)

left_frame = tk.Frame(main_frame, bg="#f4f6f9")
left_frame.pack(side="left", padx=20)

right_frame = tk.Frame(main_frame, bg="#f4f6f9")
right_frame.pack(side="right", padx=20)

tk.Label(left_frame, text="Password Vault",
         font=("Arial", 16, "bold"),
         bg="#f4f6f9").pack(pady=10)

tk.Label(left_frame, text="Website:", bg="#f4f6f9").pack(anchor="w")
entry_website = tk.Entry(left_frame, width=30)
entry_website.pack(pady=5)

tk.Label(left_frame, text="Username:", bg="#f4f6f9").pack(anchor="w")
entry_username = tk.Entry(left_frame, width=30)
entry_username.pack(pady=5)

tk.Label(left_frame, text="Password:", bg="#f4f6f9").pack(anchor="w")
entry_pass = tk.Entry(left_frame, show="*", width=30)
entry_pass.pack(pady=5)

toggle_btn = tk.Button(left_frame, text="Show", command=toggle_password)
toggle_btn.pack(pady=5)

tk.Button(left_frame, text="Generate Password",
          command=generate_password).pack(pady=5)

tk.Button(left_frame, text="Add", width=15,
          command=add_password).pack(pady=5)

tk.Button(left_frame, text="View", width=15,
          command=view_password).pack(pady=5)

tk.Button(left_frame, text="Delete", width=15,
          command=delete_password).pack(pady=5)


# Website List Section
tk.Label(right_frame, text="Saved Websites",
         font=("Arial", 14, "bold"),
         bg="#f4f6f9").pack(pady=10)

website_listbox = tk.Listbox(right_frame, width=30, height=15)
website_listbox.pack()

website_listbox.bind("<<ListboxSelect>>", on_select)

tk.Button(right_frame, text="Refresh List",
          command=refresh_list).pack(pady=10)


root.mainloop()