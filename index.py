import tkinter as tk
from tkinter import messagebox


def check_strength():
    password = entry.get()
    length = len(password)

    if length == 0:
        result_label.config(text="Please enter a password", fg="red")
    elif length < 6:
        result_label.config(text="Weak Password", fg="red")
    elif 6 <= length <= 10:
        result_label.config(text="Moderate Password", fg="orange")
    else:
        result_label.config(text="Strong Password", fg="green")


# GUI setup
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.configure(bg="white")

title_label = tk.Label(root, text="Enter Your Password",
                       font=("Helvetica", 14), bg="Grey")
title_label.pack(pady=10)

entry = tk.Entry(root, show="*", font=("Helvetica", 12), width=30)
entry.pack(pady=10)

check_button = tk.Button(root, text="Check Strength", command=check_strength, font=(
    "Helvetica", 12), bg="#4CAF50", fg="white")
check_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Helvetica", 12), bg="#f0f0f0")
result_label.pack(pady=10)

root.mainloop()
