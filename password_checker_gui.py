import tkinter as tk
from tkinter import messagebox
import re

def check_password_strength():
    password = entry.get()
    strength = 0
    remarks = ""

    # Length check
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "❌ Password should be at least 8 characters long.\n"

    # Uppercase check
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks += "❌ Add at least one uppercase letter.\n"

    # Lowercase check
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks += "❌ Add at least one lowercase letter.\n"

    # Digit check
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks += "❌ Add at least one digit.\n"

    # Special character check
    if re.search(r"[@$!%*?&#]", password):
        strength += 1
    else:
        remarks += "❌ Add at least one special character (@$!%*?&#).\n"

    # Strength feedback
    if strength == 5:
        remarks += "\n✅ Strong password!"
    elif 3 <= strength < 5:
        remarks += "\n⚠️ Medium strength password. Consider improving."
    else:
        remarks += "\n🚨 Weak password! Please improve."

    messagebox.showinfo("Password Strength", remarks)


# GUI setup
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x200")

label = tk.Label(root, text="Enter your password:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, show="*", width=30, font=("Arial", 12))
entry.pack(pady=5)

check_button = tk.Button(root, text="Check Strength", command=check_password_strength, font=("Arial", 12), bg="blue", fg="white")
check_button.pack(pady=10)

root.mainloop()
