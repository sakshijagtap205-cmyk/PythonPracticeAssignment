import json
import os

FILE_NAME = "bank_data.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {"balance": 10000}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def check_balance(data):
    print(f"Current Balance: ₹{data['balance']}")

def deposit(data):
    amount = float(input("Enter deposit amount: ₹"))
    if amount > 0:
        data["balance"] += amount
        save_data(data)
        print("Amount Deposited Successfully!")
    else:
        print("Invalid Amount!")

def withdraw(data):
    amount = float(input("Enter withdrawal amount: ₹"))
    if 0 < amount <= data["balance"]:
        data["balance"] -= amount
        save_data(data)
        print("Please Collect Your Cash!")
    else:
        print("Insufficient Balance or Invalid Amount!")

def main():
    data = load_data()

    while True:
        print("\n===== ATM BANKING SYSTEM =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            check_balance(data)
        elif choice == "2":
            deposit(data)
        elif choice == "3":
            withdraw(data)
        elif choice == "4":
            print("Thank You for Banking!")
            break
        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    main()