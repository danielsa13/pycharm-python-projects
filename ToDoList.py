import tkinter as tk
from tkinter import ttk

#Anytime you go for a vacation of coding just remember, tk and ttk
#.grid() gives you more control
#.pack() is just vertical alignment
#you can use sticky to make the widget extend the whole width of the column, row or both with sticky = EW or NSEW
#TTK doesn't have list boxes
#Pack and grid can't be used simultaneously normally unless one is in a frame when used
#I don't know how to explain what a frame is to you. Ask chatgpt

root = tk.Tk()
root.title("To Do List")
root.geometry("400x400")

def select_all(event=None):
    listbox.select_set(0, tk.END)
    return "break"

def clearselection(event=None):
    listbox.select_clear(0, tk.END)
    return "break"

def addtask(event=None):
    user = entry.get()
    listbox.insert(tk.END, user)
    entry.delete(0, tk.END)


def deletetask(event=None):
    deluser = listbox.curselection()
    if deluser:
        listbox.delete(deluser[0])
        noneselected.config(text=" ")
    else:
        noneselected.config(text="No task selected")

entry = ttk.Entry(root)
entry.bind("<Return>", addtask)
entry.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="EW")

listbox = tk.Listbox(root, width=40, height=5)
listbox.bind("<BackSpace>", deletetask)
listbox.bind("<Command-a>", select_all)
listbox.bind("<Command-d>", clearselection)
listbox.grid(column=0, row=2, columnspan=2, padx=10, pady=10, sticky="NSEW")

addbutton = ttk.Button(root, text="Add Task ✅", command=addtask)
addbutton.grid(column=0, row=1, columnspan=2, sticky="EW", padx=10, pady=10)

noneselected = ttk.Label(root, text=" ")
noneselected.grid(column=0, row=3, columnspan=2, sticky="EW", padx=10, pady=10)

deletebutton = ttk.Button(root, text="Delete Task", command=deletetask)
deletebutton.grid(column=0, row=4, sticky="EW", padx=10, pady=10)

deleteall = ttk.Button(root, text="Delete All 🗂️", command=lambda: listbox.delete(0, tk.END))
deleteall.grid(column=1, row=4, sticky="EW", padx=10, pady=10)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(2, weight=1)

root.mainloop()