import os
import string
import tkinter as tk
from operator import truediv

root = tk.Tk()
root.title("Strong Password Generator")
root.geometry("400x400")

while True:
    label = tk.Label(root, text="Click the button below to generate strong password")
    label.pack()

    password_length = 19

    char_pool = string.ascii_letters + string.digits + string.punctuation
    num_pool = string.digits

    def generate():
        password = ""
        for i in range(password_length):
            rand_int = ord(os.urandom(1))
            index = rand_int % len(char_pool)
            char = char_pool[index]
            password += char

        password_label.configure(text=password)

    button = tk.Button(root, text="Generate Strong Password", command=generate)
    button.pack()

    password_label = tk.Label(root, text=" ")
    password_label.pack()


    root.mainloop()