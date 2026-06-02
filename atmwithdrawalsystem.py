try:
    account_balance = float(input("Enter Account Balance: "))
    withdraw = float(input("Enter Withdrawal Amount: "))

    if withdraw <= 0:
        raise ValueError("Withdrawal amount must be greater than 0.")

    if withdraw > account_balance:
        raise ValueError("Insufficient balance.")

    account_balance -= withdraw

    print("Transaction Successful")
    print("Remaining Balance:", account_balance)

except ValueError as exception:
    print("Error:", exception)

finally:
    print("Thank you for using our ATM.")