import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Prime Factor Square Root")
root.geometry("380x320")


title = tk.Label(root, text="Prime Factor Square Root Calculator", font=("Arial", 16, "bold"))
title.pack(pady=10)

tk.Label(root, text="Enter a number:", font=("Arial", 12)).pack()
num_entry = tk.Entry(root, font=("Arial", 12), width=15)
num_entry.pack(pady=5)

# RESULT LABELS
factor_label = tk.Label(root, text="", font=("Arial", 12))
factor_label.pack(pady=10)

root_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
root_label.pack(pady=10)


# -------- PRIME FACTOR + ROOT LOGIC --------
def prime_factors(n):
    """Return list of prime factors (including repetition)."""
    factors = []
    i = 2
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 1
    if n > 1:
        factors.append(n)
    return factors


def compute_root():
    try:
        num = int(num_entry.get())
        if num <= 1:
            messagebox.showerror("Error", "Enter a number greater than 1")
            return
    except:
        messagebox.showerror("Error", "Enter a valid integer")
        return

    # Prime factorization
    factors = prime_factors(num)

    # Show factors
    factor_label.config(text=f"Prime Factors: {factors}")

    # Compute square-root from repeated primes
    root_val = 1
    i = 0
    while i < len(factors):
        count = factors.count(factors[i])
        if count >= 2:
            root_val *= factors[i] ** (count // 2)
        i += count

    root_label.config(text=f"Square Root (Integer Part): {root_val}")


# BUTTON
btn = tk.Button(root, text="Compute", font=("Arial", 14), width=12, command=compute_root)
btn.pack(pady=10)


root.mainloop()
