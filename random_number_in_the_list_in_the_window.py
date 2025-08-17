import tkinter as tk
import random

def generate_list(size=10, low=1, high=50):
    return [random.randint(low, high) for _ in range(size)]

random_list = generate_list()

def check_guess():
    s = entry.get().strip()
    if s == "":
        result_label.config(text="Please enter a number.")
        return
    try:
        guess = int(s)
    except ValueError:
        result_label.config(text="Please enter a valid integer.")
        return

    if guess in random_list:
        result_label.config(text=f"{guess} is in the list!")
    else:
        result_label.config(text=f"{guess} is NOT in the list.")

def show_list():
    result_label.config(text=f"The list: {random_list}")

def regenerate():
    global random_list
    random_list = generate_list()
    result_label.config(text="new list generated.")

root = tk.Tk()
root.title("Guess the Number")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack()

label = tk.Label(frame, text="Guess a number between 1 and 50:")
label.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0,5))

entry = tk.Entry(frame)
entry.grid(row=1, column=0, columnspan=3, sticky="we")

check_button = tk.Button(frame, text="Check Guess", command=check_guess)
check_button.grid(row=2, column=0, pady=5)

show_button = tk.Button(frame, text="Show List", command=show_list)
show_button.grid(row=2, column=1, pady=5)

regen_button = tk.Button(frame, text="New List", command=regenerate)
regen_button.grid(row=2, column=2, pady=5)

result_label = tk.Label(frame, text="")
result_label.grid(row=3, column=0, columnspan=3, pady=(5,0))

exit_button = tk.Button(frame, text="Exit", command=root.destroy)
exit_button.grid(row=4, column=0, columnspan=3, pady=(10,0))

root.mainloop()