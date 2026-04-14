balance = 1000


def check_balance(balance):
    print(f"Your current balance is {balance}")


def deposit(balance, amount):
    if amount <= 0:
        print("invalid amount")
        return balance
    else:
        print("amount deposited successfully")
        balance += amount
        return balance


def withdraw(balance, amount):
    if amount <= 0:
        print("Invalid amount")
        return balance
    if amount > balance:
        print("Insufficient funds.")
        return balance
    else:
        print("Amount withdrawn successfully.")
        balance -= amount
        return balance


while True:
    print("1.check balance")
    print("2.deposit money")
    print("3.withdraw money")
    print("4.exit")
    choice = input("Enter choice: ")

    if choice == "1":
        check_balance(balance)

    elif choice == "2":
        deposit_amount = float(input("Enter deposit amount: "))
        balance = deposit(balance, deposit_amount)
        check_balance(balance)

    elif choice == "3":
        withdrawal_amount = float(input("Enter withdrawal amount: "))
        balance = withdraw(balance, withdrawal_amount)
        check_balance(balance)

    elif choice == "4":
        break
    else:
        print("invalid choice")
