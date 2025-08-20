#LOGIN SYSTEM
#ALLOW USERS TO ENTER AND SAVE USERNAMES AND PASSWORDS
#HASH PASSWORDS AND STORE THEM
#WE NEED TO BE ABLE TO VERIFY PASSWORDS

import json
import hashlib
import os
import secrets
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Login System")
root.geometry("500x500")

if not os.path.exists('users.json'):
    with open("users.json", 'w') as f:
        json.dump({}, f)



def SignUp(event=None):
    username = UserEntry.get()
    password = PasswordEntry.get()

    while username == '' or password == '':
        username = UserEntry.get()
        password = PasswordEntry.get()

    salt = secrets.token_hex(16)
    combined = password + salt
    hash = hashlib.sha256(combined.encode()).hexdigest()

    try:
        with open("users.json", 'r') as f:
            users = json.load(f)
    except FileNotFoundError:
        users = {}

    users[username] = {
        "salt": salt,
        "password": hash,
    }

    with open("users.json", 'w') as f:
        json.dump(users, f, indent=4)

    Empty.configure(text="Sign Up Successful")
    UserEntry.delete(0, tk.END)
    PasswordEntry.delete(0, tk.END)

def LogIn(event=None):
    usernameh = UserEntry.get()
    passwordh = PasswordEntry.get()

    while usernameh == '' or passwordh == '':
        Empty.configure(text="Please enter your username AND password.")
        usernameh = UserEntry.get()
        passwordh = PasswordEntry.get()

    with open("users.json", 'r') as f:
        users = json.load(f)

    if usernameh in users:
        stored_salt = users[usernameh]["salt"]
        combined_hash = passwordh + stored_salt
        hashed = hashlib.sha256(combined_hash.encode()).hexdigest()

        if hashed == users[usernameh]["password"]:
            Empty.configure(text="Welcome " + usernameh, fg="green")
        else:
            Empty.configure(text="Incorrect password", fg="red")
    else:
        Empty.configure(text="User not found", fg="red")

    UserEntry.delete(0, tk.END)
    PasswordEntry.delete(0, tk.END)

    if remember_var.get():
        with open("remember_me.txt", 'w') as f:
            f.write(usernameh)
    else:
        if os.path.exists("remember_me.txt"):
            os.remove("remember_me.txt")

def ShowPassword(event=None):
    if PasswordEntry.cget('show') == '':
        PasswordEntry.configure(show="*")
        ShowPasswordButton.configure(text="👁️")
    else:
        PasswordEntry.configure(show="")
        ShowPasswordButton.configure(text="🙈")

def DeleteAccount(event=None):
    username = UserEntry.get()
    password = PasswordEntry.get()

    while username == "" or password == "":
        Empty.configure(text="Please enter your username AND password.")

    with open("users.json", 'r') as f:
        users = json.load(f)

    if username in users:
        stored_salt = users[username]["salt"]
        combined_hash = password + stored_salt
        hashed = hashlib.sha256(combined_hash.encode()).hexdigest()

        if hashed == users[username]["password"]:
            users.pop(username)
            Empty.configure(text=username+"Deleted", fg="green")
        else:
            Empty.configure(text="Incorrect password", fg="red")
    else:
        Empty.configure(text="User not found", fg="red")

    UserEntry.delete(0, tk.END)
    PasswordEntry.delete(0, tk.END)

    with open("users.json", 'w') as f:
        json.dump(users, f, indent=4)

UserLabel = ttk.Label(root, text="Username: ")
UserLabel.grid(column=0, row=1, padx=10, pady=10, sticky="EW")

UserEntry = ttk.Entry(root)
UserEntry.grid(column=1, row=1, padx=10, pady=10, sticky="EW")

if os.path.exists('remember_me.txt'):
    with open("remember_me.txt", 'r') as f:
        UserEntry.insert(0, f.read())

PasswordLabel = ttk.Label(root, text="Password: ")
PasswordLabel.grid(column=0, row=2, padx=10, pady=10, sticky="EW")

PasswordEntry = ttk.Entry(root)
PasswordEntry.grid(column=1, row=2, padx=10, pady=10, sticky="EW")

ShowPasswordButton = ttk.Button(root, text="", command=ShowPassword)
ShowPasswordButton.grid(column=2, row=2, padx=10, pady=10, sticky="EW")

Empty = tk.Label(root, text=" ")
Empty.grid(column=0, row=3, padx=10, pady=10, sticky="EW")

SignUpButton = ttk.Button(root, text="Sign Up", command=SignUp)
SignUpButton.grid(column=0, row=4, padx=10, pady=10)

LogInButton = ttk.Button(root, text="Log In", command=LogIn)
LogInButton.grid(column=2, row=4, padx=10, pady=10)

remember_var = tk.BooleanVar()
RememberMe = ttk.Checkbutton(root, text="Remember Me", variable=remember_var)
RememberMe.grid(column=1, row=5, padx=10, pady=10)

DeleteButton = ttk.Button(root, text='Delete Account', command=DeleteAccount)
DeleteButton.grid(column=1, row=6, padx=10, pady=10)



root.mainloop()


