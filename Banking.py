import os
from datetime import datetime

CUSTOMERS_FILE = "customers.txt"
TRANSACTIONS_FILE = "transactions.txt"

def load_customers():
    customers = {}
    try:
        with open(CUSTOMERS_FILE, "r") as f:
            for line in f:
                name, acc_no, balance = line.strip().split(",")
                customers[acc_no] = {"name": name, "balance": float(balance)}
    except FileNotFoundError:
        print("Customers file not found. Creating new one...")
        open(CUSTOMERS_FILE, "w").close()
    return customers

def save_customers(customers):
    with open(CUSTOMERS_FILE, "w") as f:
        for acc_no, data in customers.items():
            f.write(f"{data['name']},{acc_no},{data['balance']}\n")

def log_transaction(acc_no, action, amount):
    with open(TRANSACTIONS_FILE, "a") as f:
        f.write(f"{datetime.now()}, {acc_no}, {action}, {amount}\n")

def create_account(customers):
    name = input("Enter customer name: ")
    initial_deposit = float(input("Enter initial deposit amount: "))

    if customers:
        new_acc_no = str(int(max(customers.keys())) + 1)
    else:
        new_acc_no = "1001" 

    customers[new_acc_no] = {"name": name, "balance": initial_deposit}
    save_customers(customers)
    log_transaction(new_acc_no, "Account Created", initial_deposit)

    print(f" Account created successfully!")
    print(f"Name: {name}, Account Number: {new_acc_no}, Balance: {initial_deposit}")
    

def deposit(customers, acc_no, amount):
    if acc_no in customers:
        customers[acc_no]["balance"] += amount
        save_customers(customers)
        log_transaction(acc_no, "Deposit", amount)
        print(f" Deposited {amount}. New Balance = {customers[acc_no]['balance']}")
    else:
        print("Account not found.")

def withdraw(customers, acc_no, amount):
    if acc_no in customers:
        if customers[acc_no]["balance"] >= amount:
            customers[acc_no]["balance"] -= amount
            save_customers(customers)
            log_transaction(acc_no, "Withdrawal", amount)
            print(f" Withdrew {amount}. New Balance = {customers[acc_no]['balance']}")
        else:
            print(" Insufficient balance.")
    else:
        print(" Account not found.")

def menu():
    customers = load_customers()
    while True:
        print("\n Banking System Menu")
        print('1. Create account.')
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice in ["2", "3", "4"]:
            acc_no = input("Enter Account Number: ")

        if choice == "1":
            create_account(customers) 
        elif choice =="2":
            amt=float(input('Enter amount to deposit:'))
            deposit(customers, acc_no, amt)
        elif choice == "3":  
            amt = float(input("Enter amount to withdraw: "))
            withdraw(customers, acc_no, amt)
        elif choice == "4":  
            if acc_no in customers:
                print(f" Balance: {customers[acc_no]['balance']}")
            else:
                print("Account not found.")
        elif choice == "5": 
            print(" Exiting Banking System.")
            break
        else:
            print(" Invalid choice.")

if __name__ == "__main__":
    menu()
