import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('Button Clicking Game')

i=0
value = 1
rebirth_value = 100

Score = ttk.Label(root, text=f"Score: {i}", font=("Arial", 300))
Score.pack()

def increment():
    global i
    global value
    i += value
    Score.configure(text=f"Score: {i}", font=("Arial", 300))
    Rebirth_Label.configure(text=f"", font=("Arial", 24))

def RebirthStats():
    global i
    global value
    global rebirth_value
    if i >= rebirth_value:
        i = 0
        value = value * 2
        Score.configure(text=f"Score: {i}", font=("Arial", 300))
    else:
        Rebirth_Label.configure(text=f"Cannot rebirth", font=("Arial", 24))

Button = ttk.Button(root, text="Click Me", command=increment)
Button.pack()

Rebirth_Label = ttk.Label(root, text=" ", font=("Arial", 100))
Rebirth_Label.pack()

Rebirth = ttk.Button(root, text="Rebirth", command=RebirthStats)
Rebirth.pack()

root.mainloop()

