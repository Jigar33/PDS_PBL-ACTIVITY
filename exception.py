def withdraw_money(balance, amount):
    try:
        # Attempt to calculate the remaining balance
        remaining_balance = balance - amount

        if amount < 0:
            raise ValueError("Amount cannot be negative.")

        if amount > balance:
            raise ValueError("Insufficient balance.")

        print(f"Withdrawal Successful: ₹{amount}")
        print(f"Remaining Balance: ₹{remaining_balance}")

    except ValueError as error:
        print(f"Error: {error}")

    except TypeError:
        print("Error: Invalid data type provided for balance or amount.")

    finally:
        print("Transaction attempt finished.\n")

withdraw_money(5000, 2000)     # Successful transaction
withdraw_money(5000, 6000)     # Triggers ValueError
withdraw_money(5000, "2000")   # Triggers TypeError