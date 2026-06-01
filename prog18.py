balance = 10000

amount = int(input("Enter the amount to withdraw: "))

if amount <= balance:

    if amount % 100 == 0:
        print("Please collect your cash.")

    else:
        print("Amount should be in multiples of 100.")

else:
    print("Insufficient balance.")
    