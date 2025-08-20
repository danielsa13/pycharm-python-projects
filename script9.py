import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry("300x300")

# Your normal grid rows
UserLabel = tk.Label(root, text="Username:")
UserLabel.grid(row=0, column=0, sticky="W")

UserEntry = tk.Entry(root)
UserEntry.grid(row=0, column=1)

# Now you want a centered message:
MessageLabel = tk.Label(root, text="Welcome!", font=("Arial", 18))
MessageLabel.grid(row=1, column=0, columnspan=2, pady=10)

root.mainloop()
