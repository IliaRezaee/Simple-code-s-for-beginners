import tkinter as tk

root = tk.Tk()
root.title("Mouse on letter's")

letter_colors = {
    "A": "red",
    "B": "blue",
    "C": "green",
    "D": "yellow",
    "E": "purple"
}

def on_enter(event, color_name):
    print(f"Color: {color_name.capitalize()}")

for letter, color in letter_colors.items():
    lbl = tk.Label(root, text=letter, font=("Arial", 24), fg=color, width=5)
    lbl.pack(pady=5)

    lbl.bind("<Enter>", lambda e, c=color: on_enter(e, c))

root.mainloop()