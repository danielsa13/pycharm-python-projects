#RANDOM USERNAME GENERATION

import tkinter as tk
from tkinter import ttk
import faker
import os
import json
import secrets
import hashlib
from faker import Faker

# Get user's home directory
HOME_DIR = os.path.expanduser("~")
APP_DIR = os.path.join(HOME_DIR, "MyLoginAppData")

# Make sure it exists
os.makedirs(APP_DIR, exist_ok=True)

LOGIN_PATH = os.path.join(APP_DIR, "login.json")

if not os.path.exists("login.json"):
    with open("login.json", "w") as f:
        json.dump({}, f)


root = tk.Tk()
root.title("Random Username Generator")
root.geometry("500x700")

def GenerateUsername(event=None):
    username = faker.Faker().user_name()
    Empty.configure(text=f"{username}")

def SaveUsername(event=None):
    Password = PasswordEntry.get()
    Username = Empty.cget("text").strip()
    if Password == " " or Username == " ":
        Error.configure(text=f"No username or password")
        return

    salt = secrets.token_hex(16)
    combined = salt + Password
    hash = hashlib.sha256(combined.encode()).hexdigest()

    try:
        with open("login.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}

    data[Username]={
        "salt": salt,
        "Password": hash
    }

    UserList.insert(tk.END, Username)

    with open("login.json", "w") as f:
        json.dump(data, f, indent=4)

    PasswordEntry.delete(0, tk.END)
    Error.configure(text="")
    Error.configure(text="Successfully Saved")
    Empty.configure(text="")

def LogIn(event=None):
    username = LogInEnterUser.get()
    password = LogInEnterPassword.get()

    if username == "" or password == "":
        ErrorLog.configure(text="No username or password")
        return

    with open("login.json", "r") as f:
        data = json.load(f)

    if username in data:
        stored_salt = data[username]["salt"]
        combined_salt = stored_salt + password
        hashver = hashlib.sha256(combined_salt.encode()).hexdigest()
        if hashver == data[username]["Password"]:
            ErrorLog.configure(text=f"Welcome {username}")
        else:
            ErrorLog.configure(text=f"Incorrect Password")
    else:
        ErrorLog.configure(text=f"User doesn't exist")

    LogInEnterUser.delete(0, tk.END)
    LogInEnterPassword.delete(0, tk.END)

def deleteall(event=None):
    os.remove("login.json")
    UserList.delete(0, tk.END)

Empty = ttk.Label(root,  text=" ")
Empty.grid(column=1, row=0, columnspan=2, padx=4, pady=4,sticky="EW")

RandomGenerator = ttk.Button(root, text="Random username", command=GenerateUsername)
RandomGenerator.grid(column=0, row=0, padx=4, pady=4,sticky="EW")

PasswordEnter = ttk.Label(root, text="Password: ")
PasswordEnter.grid(column=0, row=2, padx=4, pady=4, sticky="EW")

PasswordEntry = ttk.Entry(root)
PasswordEntry.grid(column=1, row=2, columnspan=2, padx=4, pady=4, sticky="EW")

Error = ttk.Label(root, text=" ")
Error.grid(column=0, row=3, padx=2, pady=2, sticky="EW")

SaveButton = ttk.Button(root, text="Save User", command=SaveUsername)
SaveButton.grid(column=0, row=4, columnspan=2, pady=10, padx=2)

LogInLabel = ttk.Label(root, text="Login", font=("Arial", 30))
LogInLabel.grid(column=0, row=5, padx=4, pady=10, columnspan=2)

UserLogin = ttk.Label(root, text="Username:")
UserLogin.grid(column=0, row=6, padx=4, pady=4,sticky="EW")

LogInEnterUser = ttk.Entry(root)
LogInEnterUser.grid(column=1, row=6, columnspan=2, padx=10, pady=10, sticky="EW")

PasswordLogin = ttk.Label(root, text="Password:")
PasswordLogin.grid(column=0, row=7, padx=4, pady=4, sticky="NSEW")

LogInEnterPassword = ttk.Entry(root)
LogInEnterPassword.grid(column=1, row=7, columnspan=2, padx=4, pady=4, sticky="EW")

ErrorLog = ttk.Label(root, text=" ")
ErrorLog.grid(column=0, row=9, padx=4, pady=10, columnspan=2)

LogIn = ttk.Button(root, text="Log In", command=LogIn)
LogIn.grid(column=0, row=10, columnspan=2, padx=4, pady=10)

UserListLabel = ttk.Label(root, text="Users", font=("Arial", 30))
UserListLabel.grid(column=0, row=11, columnspan=2, padx=4, pady=4)

UserList = tk.Listbox(root)
UserList.grid(column=0, row=12, columnspan=2, padx=4, pady=4, sticky="NSEW")

with open("login.json", "r") as f:
    data = json.load(f)
for i in data:
    UserList.insert(tk.END, f"{i}")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

deleteallusers = ttk.Button(root, text="Delete all", command=deleteall)
deleteallusers.grid(column=0, row=13, columnspan=2, padx=4, pady=4)

root.mainloop()