import tkinter as tk
from tkinter import messagebox

# Encryption function
def encrypt():
    text = plain.get("1.0", tk.END).strip()

    # Check text
    if text == "":
        messagebox.showerror("Error", "Enter Plain Text")
        return

    # Check key
    if key_entry.get() == "":
        messagebox.showerror("Error", "Enter Key")
        return

    key = int(key_entry.get())

    result = ""

    for ch in text:
        if ch.isalpha():
            result += chr(ord(ch) + key)
        else:
            result += ch

    cipher.delete("1.0", tk.END)
    cipher.insert(tk.END, result)


# Main Window
root = tk.Tk()
root.title("MODIFIED CAESAR CIPHER")
root.geometry("650x400")


# Heading
title = tk.Label(root, text="MODIFIED CAESAR CIPHER",
                 font=("Arial", 16, "bold"))
title.pack(pady=20)


# Plain Text
tk.Label(root, text="Plain Text").place(x=80, y=80)

plain = tk.Text(root, height=6, width=20)
plain.place(x=40, y=110)


# Key Label and Entry
tk.Label(root, text="Key").place(x=300, y=80)

key_entry = tk.Entry(root, width=10)
key_entry.place(x=285, y=110)


# Encrypt Button
button = tk.Button(root, text="Encrypt", command=encrypt)
button.place(x=290, y=160)


# Cipher Text
tk.Label(root, text="Cipher Text").place(x=500, y=80)

cipher = tk.Text(root, height=6, width=20)
cipher.place(x=450, y=110)


root.mainloop()