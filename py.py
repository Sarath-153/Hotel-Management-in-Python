import tkinter as tk
from tkinter import messagebox
from datetime import datetime

USER_FILE = "users.txt"
PROFIT_FILE = "day_profit.txt"

def save_user(username, password):
    with open(USER_FILE, "a") as f:
        f.write(f"{username},{password}\n")

def user_exists(username, password):
    try:
        with open(USER_FILE, "r") as f:
            for line in f:
                u, p = line.strip().split(",")
                if u == username and p == password:
                    return True
    except FileNotFoundError:
        return False
    return False

def record_profit(amount):
    now = datetime.now()
    with open(PROFIT_FILE, "a", encoding="utf-8") as f:
        f.write(f"{now.strftime('%Y-%m-%d %H:%M:%S')} - ₹{amount}\n")

def get_daily_profit():
    try:
        with open(PROFIT_FILE, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "No profit recorded yet."

def show_login():
    def login():
        username = entry_username.get()
        password = entry_password.get()
        if user_exists(username, password):
            messagebox.showinfo("Success", f"Welcome, {username}!")
            login_window.destroy()
            if username.lower() == "admin":
                show_profit_page(username)
            else:
                show_order_page(username)
        else:
            messagebox.showerror("Error", "Invalid credentials.")

    def go_to_register():
        login_window.destroy()
        show_register()

    login_window = tk.Tk()
    login_window.title("Food Flash - Login")
    login_window.geometry("400x300")

    tk.Label(login_window, text="Username", font=("Arial", 12)).pack(pady=5)
    entry_username = tk.Entry(login_window, font=("Arial", 12))
    entry_username.pack()

    tk.Label(login_window, text="Password", font=("Arial", 12)).pack(pady=5)
    entry_password = tk.Entry(login_window, show="*", font=("Arial", 12))
    entry_password.pack()

    tk.Button(login_window, text="Login", command=login, font=("Arial", 12)).pack(pady=15)
    tk.Button(login_window, text="Register", command=go_to_register, font=("Arial", 10)).pack()

    login_window.mainloop()

def show_register():
    def register():
        username = entry_username.get()
        password = entry_password.get()
        if username and password:
            save_user(username, password)
            messagebox.showinfo("Success", "Registration successful!")
            register_window.destroy()
            show_login()
        else:
            messagebox.showerror("Error", "Please fill out all fields.")

    register_window = tk.Tk()
    register_window.title("Food Flash - Register")
    register_window.geometry("400x300")

    tk.Label(register_window, text="New Username", font=("Arial", 12)).pack(pady=5)
    entry_username = tk.Entry(register_window, font=("Arial", 12))
    entry_username.pack()

    tk.Label(register_window, text="New Password", font=("Arial", 12)).pack(pady=5)
    entry_password = tk.Entry(register_window, show="*", font=("Arial", 12))
    entry_password.pack()

    tk.Button(register_window, text="Register", command=register, font=("Arial", 12)).pack(pady=15)

    register_window.mainloop()

def show_order_page(username):
    def place_order():
        selected_items = []
        total = 0

        for food, var in veg_vars.items():
            if var.get():
                selected_items.append(food)
                total += veg_menu[food]

        for food, var in nonveg_vars.items():
            if var.get():
                selected_items.append(food)
                total += nonveg_menu[food]

        if selected_items:
            now = datetime.now()
            record_profit(total)
            print_bill(username, selected_items, total, now)
        else:
            messagebox.showerror("Error", "Please select at least one item.")

    def print_bill(user, items, total, order_time):
        bill_window = tk.Toplevel(order_window)
        bill_window.title("Food Flash - Your Bill")
        bill_window.geometry("350x400")

        tk.Label(bill_window, text=f"Bill for {user}", font=("Arial", 14)).pack(pady=5)
        tk.Label(bill_window, text=f"Order Date & Time: {order_time.strftime('%Y-%m-%d %H:%M:%S')}", font=("Arial", 10)).pack(pady=3)

        for item in items:
            price = veg_menu.get(item, nonveg_menu.get(item, 0))
            tk.Label(bill_window, text=f"{item} - ₹{price}", font=("Arial", 11)).pack()

        tk.Label(bill_window, text=f"Total: ₹{total}", font=("Arial", 12, "bold")).pack(pady=10)

    order_window = tk.Tk()
    order_window.title("Food Flash - Order")
    order_window.geometry("500x600")

    tk.Label(order_window, text=f"Welcome, {username}!", font=("Arial", 16)).pack(pady=10)

    content_frame = tk.Frame(order_window)
    content_frame.pack()

    tk.Label(content_frame, text="Veg Items:", font=("Arial", 14, "underline")).pack(pady=5)
    veg_menu = {"Paneer Pizza": 120, "Veg Biryani": 100, "Pasta": 90}
    veg_vars = {}
    for food, price in veg_menu.items():
        var = tk.BooleanVar()
        tk.Checkbutton(content_frame, text=f"{food} - ₹{price}", variable=var, font=("Arial", 12), anchor="w", width=25).pack()
        veg_vars[food] = var

    tk.Label(content_frame, text="Non-Veg Items:", font=("Arial", 14, "underline")).pack(pady=10)
    nonveg_menu = {"Chicken Burger": 130, "Mutton Biryani": 150, "Fish Fry": 110}
    nonveg_vars = {}
    for food, price in nonveg_menu.items():
        var = tk.BooleanVar()
        tk.Checkbutton(content_frame, text=f"{food} - ₹{price}", variable=var, font=("Arial", 12), anchor="w", width=25).pack()
        nonveg_vars[food] = var

    tk.Button(order_window, text="Place Order", command=place_order, font=("Arial", 14)).pack(pady=20)

    order_window.mainloop()

def show_profit_page(owner_name):
    profit_window = tk.Tk()
    profit_window.title("Food Flash - Owner Dashboard")
    profit_window.geometry("500x400")

    tk.Label(profit_window, text=f"Welcome, {owner_name} (Owner)", font=("Arial", 16)).pack(pady=10)
    tk.Label(profit_window, text="Today's Profit Records:", font=("Arial", 14)).pack(pady=5)

    profit_text = tk.Text(profit_window, wrap=tk.WORD, font=("Arial", 11))
    profit_text.insert(tk.END, get_daily_profit())
    profit_text.config(state="disabled")
    profit_text.pack(padx=10, pady=10, expand=True, fill="both")

    profit_window.mainloop()

show_login()
