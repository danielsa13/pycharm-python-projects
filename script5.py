import tkinter as tk

root = tk.Tk()
listbox = tk.Listbox(root, selectmode=tk.MULTIPLE)
listbox.pack()

for i in range(10):
    listbox.insert(tk.END, f"Task {i+1}")

def select_all(event=None):
    listbox.select_set(0, tk.END)
    return "break"

listbox.bind('<Control-a>', select_all)
listbox.bind('<Command-a>', select_all)  # For Mac Command key

root.mainloop()




