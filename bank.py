import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter.filedialog import asksaveasfilename
import csv
import hashlib
from datetime import datetime
import json

class BankSystem:
    def _init_(self, master):
        self.master = master
        self.master.title("Bank Management System")
        self.master.geometry("800x700")
        self.master.configure(bg="#2C3E50")

        # Load users from file
        self.users = self.load_users()
        self.logged_in_user = None

        # Create Account Frame
        self.create_account_frame = tk.Frame(self.master, bg='#ECF0F1', padx=20, pady=20, bd=2, relief=tk.GROOVE)
        self.create_account_frame.pack(pady=20)

        tk.Label(self.create_account_frame, text="Create Account", font=('Arial', 16, 'bold'), bg='#ECF0F1').grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(self.create_account_frame, text="Name:", font=('Arial', 12), bg='#ECF0F1').grid(row=1, column=0, padx=10, pady=10)
        tk.Label(self.create_account_frame, text="Age:", font=('Arial', 12), bg='#ECF0F1').grid(row=2, column=0, padx=10, pady=10)
        tk.Label(self.create_account_frame, text="Salary:", font=('Arial', 12), bg='#ECF0F1').grid(row=3, column=0, padx=10, pady=10)
        tk.Label(self.create_account_frame, text="PIN:", font=('Arial', 12), bg='#ECF0F1').grid(row=4, column=0, padx=10, pady=10)

        self.name_entry = tk.Entry(self.create_account_frame, font=('Arial', 12))
        self.name_entry.grid(row=1, column=1, padx=10, pady=10)
        self.age_entry = tk.Entry(self.create_account_frame, font=('Arial', 12))
        self.age_entry.grid(row=2, column=1, padx=10, pady=10)
        self.salary_entry = tk.Entry(self.create_account_frame, font=('Arial', 12))
        self.salary_entry.grid(row=3, column=1, padx=10, pady=10)
        self.pin_entry = tk.Entry(self.create_account_frame, show="*", font=('Arial', 12))
        self.pin_entry.grid(row=4, column=1, padx=10, pady=10)

        tk.Button(
            self.create_account_frame, text="Create Account", font=('Arial', 12), bg='#3498DB', fg='#FFFFFF',
            command=self.create_account, relief=tk.RAISED, padx=10, pady=5
        ).grid(row=5, column=1, pady=20)

        # Login Frame
        self.login_frame = tk.Frame(self.master, bg="#ECF0F1", padx=20, pady=20, bd=2, relief=tk.GROOVE)
        self.login_frame.pack(pady=20)

        tk.Label(self.login_frame, text="Login", font=('Arial', 16, 'bold'), bg='#ECF0F1').grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(self.login_frame, text="Name:", font=("Arial", 14), bg="#ECF0F1").grid(row=1, column=0, padx=10, pady=10)
        self.login_name_entry = tk.Entry(self.login_frame, width=20, font=("Arial", 14))
        self.login_name_entry.grid(row=1, column=1, padx=10, pady=10)
        tk.Label(self.login_frame, text="PIN:", font=("Arial", 14), bg="#ECF0F1").grid(row=2, column=0, padx=10, pady=10)
        self.login_pin_entry = tk.Entry(self.login_frame, show="*", width=20, font=("Arial", 14))
        self.login_pin_entry.grid(row=2, column=1, padx=10, pady=10)

        tk.Button(
            self.login_frame, text="Login", command=self.login, font=('Arial', 12), bg='#3498DB', fg='#FFFFFF',
            relief=tk.RAISED, padx=10, pady=5
        ).grid(row=3, column=1, padx=10, pady=10)

        # User Dashboard Frame
        self.dashboard_frame = tk.Frame(self.master, bg="#ECF0F1", padx=20, pady=20, bd=2, relief=tk.GROOVE)

        self.welcome_label = tk.Label(self.dashboard_frame, font=("Arial", 16), fg="#27AE60", bg="#ECF0F1")
        self.welcome_label.pack(pady=10)

        self.current_balance_label = tk.Label(self.dashboard_frame, font=("Arial", 14), bg="#ECF0F1")
        self.current_balance_label.pack(pady=10)

        tk.Button(
            self.dashboard_frame, text="Deposit", command=self.deposit, bg="#F1C40F", fg="black", font=("Arial", 12), relief=tk.RAISED, padx=10, pady=5
        ).pack(side=tk.LEFT, padx=10, pady=10)

        tk.Button(
            self.dashboard_frame, text="Withdraw", command=self.withdraw, bg="#E67E22", fg="white", font=("Arial", 12), relief=tk.RAISED, padx=10, pady=5
        ).pack(side=tk.LEFT, padx=10, pady=10)

        tk.Button(
            self.dashboard_frame, text="View Transactions", command=self.view_transactions, bg="#9B59B6", fg="white", font=("Arial", 12), relief=tk.RAISED, padx=10, pady=5
        ).pack(side=tk.LEFT, padx=10, pady=10)

        tk.Button(
            self.dashboard_frame, text="Export Transactions", command=self.export_transactions, bg="#2980B9", fg="white", font=("Arial", 12), relief=tk.RAISED, padx=10, pady=5
        ).pack(side=tk.LEFT, padx=10, pady=10)

        tk.Button(
            self.dashboard_frame, text="View All Customers", command=self.view_all_customers, bg="#1ABC9C", fg="white", font=("Arial", 12), relief=tk.RAISED, padx=10, pady=5
        ).pack(side=tk.LEFT, padx=10, pady=10)

        tk.Button(
            self.dashboard_frame, text="Logout", command=self.logout, bg="#E74C3C", fg="white", font=("Arial", 12), relief=tk.RAISED, padx=10, pady=5
        ).pack(side=tk.LEFT, padx=10, pady=10)

    def hash_pin(self, pin):
        return hashlib.sha256(pin.encode()).hexdigest()

    def load_users(self):
        try:
            with open('users.json', 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            return {}

    def save_users(self):
        with open('users.json', 'w') as file:
            json.dump(self.users, file)

    def create_account(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        salary = self.salary_entry.get()
        pin = self.pin_entry.get()

        if not name or not age.isdigit() or not salary.isdigit() or not pin.isdigit() or len(pin) != 4:
            messagebox.showerror("Error", "Invalid input. Please check your details.")
            return

        hashed_pin = self.hash_pin(pin)

        if hashed_pin in self.users:
            messagebox.showerror("Error", "An account with this PIN already exists.")
            return

        self.users[hashed_pin] = {
            'name': name,
            'age': int(age),
            'salary': int(salary),
            'balance': 0,
            'transactions': []
        }

        self.save_users()
        messagebox.showinfo("Success", "Account created successfully!")
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.salary_entry.delete(0, tk.END)
        self.pin_entry.delete(0, tk.END)

    def login(self):
        name = self.login_name_entry.get()
        pin = self.login_pin_entry.get()
        hashed_pin = self.hash_pin(pin)

        if hashed_pin in self.users and self.users[hashed_pin]['name'] == name:
            self.logged_in_user = self.users[hashed_pin]
            self.logged_in_user['hashed_pin'] = hashed_pin
            self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid name or PIN.")

    def show_dashboard(self):
        self.create_account_frame.pack_forget()
        self.login_frame.pack_forget()
        self.dashboard_frame.pack()

        self.welcome_label.config(text=f"Welcome, {self.logged_in_user['name']}!")
        self.update_balance()

    def update_balance(self):
        self.current_balance_label.config(text=f"Current Balance: {self.logged_in_user['balance']}")

    def deposit(self):
        amount = simpledialog.askinteger("Deposit", "Enter amount:")
        if amount and amount > 0:
            self.logged_in_user['balance'] += amount
            self.logged_in_user['transactions'].append(
                (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), f"Deposit: +{amount}")
            )
            self.update_balance()
            self.save_users()
        else:
            messagebox.showerror("Error", "Invalid amount.")

    def withdraw(self):
        amount = simpledialog.askinteger("Withdraw", "Enter amount:")
        if amount and 0 < amount <= self.logged_in_user['balance']:
            self.logged_in_user['balance'] -= amount
            self.logged_in_user['transactions'].append(
                (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), f"Withdraw: -{amount}")
            )
            self.update_balance()
            self.save_users()
        else:
            messagebox.showerror("Error", "Invalid amount or insufficient balance.")

    def view_transactions(self):
        if not self.logged_in_user['transactions']:
            messagebox.showinfo("Transactions", "No transactions available.")
            return

        transactions_window = tk.Toplevel(self.master)
        transactions_window.title("Transaction History")
        transactions_window.configure(bg="#2C3E50")

        for timestamp, transaction in self.logged_in_user['transactions']:
            tk.Label(transactions_window, text=f"{timestamp} - {transaction}", font=("Arial", 12), bg="#ECF0F1").pack(anchor='w', padx=10, pady=5)

    def view_all_customers(self):
        all_customers_window = tk.Toplevel(self.master)
        all_customers_window.title("All Customers")
        all_customers_window.configure(bg="#2C3E50")

        for hashed_pin, data in self.users.items():
            customer_info = f"Name: {data['name']}, Age: {data['age']}, Salary: {data['salary']}, Balance: {data['balance']}"
            tk.Label(all_customers_window, text=customer_info, font=("Arial", 12), bg="#ECF0F1").pack(anchor='w', padx=10, pady=5)

    def export_transactions(self):
        filepath = asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if filepath:
            with open(filepath, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Timestamp", "Transaction"])
                writer.writerows(self.logged_in_user['transactions'])
            messagebox.showinfo("Success", "Transactions exported successfully.")

    def logout(self):
        self.logged_in_user = None
        self.dashboard_frame.pack_forget()
        self.login_frame.pack(pady=20)


def main():
    root = tk.Tk()
    app = BankSystem(root)
    root.mainloop()


if _name_ == "_main_":
    main()