import tkinter as tk
from tkinter import messagebox
import sqlite3
import re
# ---------------- DATABASE ----------------
conn = sqlite3.connect("user.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
    username TEXT PRIMARY KEY,
    password TEXT
)
""")
conn.commit()

# ---------------- VERNAM CIPHER ----------------
key = "ABCDEF"

def encrypt(password):
    result = ""

    for i in range(len(password)):
        x = ord(password[i]) ^ ord(key[i % len(key)])
        result += format(x, "02x")

    return result

# ---------------- PASSWORD VALIDATION ----------------
def valid_password(password):

    if len(password) < 8:
        return False

    if not re.search("[A-Z]", password):
        return False

    if not re.search("[0-9]", password):
        return False

    if not re.search("[^A-Za-z0-9]", password):
        return False

    return True
# ---------------- REFRESH ----------------
def refresh():

    username.delete(0, tk.END)
    password.delete(0, tk.END)
    confirm.delete(0, tk.END)
# ---------------- STORE ----------------
def store():

    user = username.get()
    pwd = password.get()
    cpwd = confirm.get()

    # Check empty fields
    if user == "" or pwd == "" or cpwd == "":
        messagebox.showerror("Error", "Please fill all fields")
        return
    # Check password
    if pwd != cpwd:
        messagebox.showerror("Error", "Password does not match")
        return

    # Password rules
    if not valid_password(pwd):
        messagebox.showerror(
            "Error",
            "Password must have:\n"
            "8 characters\n"
            "1 capital letter\n"
            "1 digit\n"
            "1 special symbol"
        )
        return

    # Encrypt password
    encrypted = encrypt(pwd)

    try:

        cur.execute(
            "INSERT INTO users VALUES (?, ?)",
            (user, encrypted)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Registration Successful"
        )

        refresh()

    except sqlite3.IntegrityError:

        messagebox.showerror(
            "Error",
            "Username already exists"
        )

# ---------------- LOGIN SCREEN ----------------

def login_screen():

    global login_user, login_pass

    # Remove registration widgets
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Login")

    frame = tk.Frame(
        root,
        width=350,
        height=300,
        relief="solid",
        borderwidth=1
    )

    frame.place(x=125, y=70)

    tk.Label(
        frame,
        text="Login",
        font=("Arial", 22)
    ).place(x=135, y=20)

    # Username

    tk.Label(
        frame,
        text="Enter User name",
        relief="solid"
    ).place(x=30, y=80, width=120)

    login_user = tk.Entry(frame)

    login_user.place(
        x=180,
        y=80,
        width=120
    )

    # Password

    tk.Label(
        frame,
        text="Enter Password",
        relief="solid"
    ).place(x=30, y=125, width=120)

    login_pass = tk.Entry(
        frame,
        show="*"
    )

    login_pass.place(
        x=180,
        y=125,
        width=120
    )

    # OK

    tk.Button(
        frame,
        text="OK",
        command=check_login
    ).place(
        x=150,
        y=175,
        width=50
    )

    # Back

    tk.Button(
        frame,
        text="Back",
        command=register_screen
    ).place(
        x=145,
        y=220,
        width=60
    )
# ---------------- CHECK LOGIN ----------------

def check_login():

    user = login_user.get()
    pwd = login_pass.get()

    if user == "" or pwd == "":
        messagebox.showerror(
            "Error",
            "Please enter username and password"
        )
        return

    # Encrypt entered password
    encrypted = encrypt(pwd)

    cur.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (user, encrypted)
    )

    result = cur.fetchone()

    if result:

        messagebox.showinfo(
            "Login",
            "Login Successful"
        )

    else:

        messagebox.showerror(
            "Login",
            "Login Failed"
        )

# ---------------- REGISTRATION SCREEN ----------------

def register_screen():

    global username, password, confirm

    # Remove login widgets
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Register")

    frame = tk.Frame(
        root,
        width=500,
        height=400,
        relief="solid",
        borderwidth=1
    )

    frame.place(x=50, y=40)

    # Heading

    tk.Label(
        frame,
        text="Register",
        font=("Arial", 22)
    ).place(x=200, y=20)

    # Username

    tk.Label(
        frame,
        text="Enter User name",
        font=("Arial", 9, "bold"),
        relief="solid"
    ).place(
        x=35,
        y=90,
        width=140
    )

    username = tk.Entry(frame)

    username.place(
        x=220,
        y=90,
        width=140
    )

    # Password

    tk.Label(
        frame,
        text="Enter Password",
        font=("Arial", 9, "bold"),
        relief="solid"
    ).place(
        x=35,
        y=135,
        width=140
    )

    password = tk.Entry(
        frame,
        show="*"
    )

    password.place(
        x=220,
        y=135,
        width=140
    )

    # Confirm Password

    tk.Label(
        frame,
        text="Confirm Password",
        font=("Arial", 9, "bold"),
        relief="solid"
    ).place(
        x=35,
        y=180,
        width=140
    )

    confirm = tk.Entry(
        frame,
        show="*"
    )

    confirm.place(
        x=220,
        y=180,
        width=140
    )

    # Refresh

    tk.Button(
        frame,
        text="Refresh",
        command=refresh
    ).place(
        x=55,
        y=270,
        width=70
    )

    # Store

    tk.Button(
        frame,
        text="Store",
        command=store
    ).place(
        x=190,
        y=270,
        width=70
    )

    # Login

    tk.Button(
        frame,
        text="Login",
        command=login_screen
    ).place(
        x=330,
        y=270,
        width=70
    )
# ---------------- MAIN WINDOW ----------------
root = tk.Tk()

root.title("Register")

root.geometry("600x480")

root.resizable(False, False)

register_screen()

root.mainloop()

conn.close()