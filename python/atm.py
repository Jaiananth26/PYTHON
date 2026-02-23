print("----------------Welcome to INDIA no 1 ATM----------------")
print("Select the Language:")
print("1.Tamil")
print("2.English")
print("3.Hindi")

n = int(input())

if n == 1:
    print("Sorry the process is going on, so select (2) English.")

elif n == 3:
    print("Sorry the process is going on, so select (2) English.")

elif n == 2:
    print("Select what do you do")
    print("1.Balance enquiry")
    print("2.Cash withdrawal")
    print("3.Cash deposit")
    print("4.Apply for a loan")

    a = int(input())

    # Balance Enquiry
    if a == 1:
        print("Enter the PIN number:")
        b = int(input())

        if b == 0000:
            print("Your Bank Balance is: $15678.34")
        else:
            print("Wrong PIN")

    # Cash Withdrawal
    elif a == 2:
        print("Enter the PIN number:")
        b = int(input())

        if b == 0000:
            print("Enter the withdrawal amount:")
            w = int(input())
            print("Please collect your cash:", w)
            print("Thank you for using ATM")
        else:
            print("Wrong PIN")

    # Cash Deposit
    elif a == 3:
        print("Enter the Deposit Amount:")
        c = int(input())

        print("Select the account to deposit:")
        print("1.Current Account")
        print("2.Savings Account")

        acc = int(input())

        if acc == 1:
            print("Amount", c, "deposited to Current Account")
        elif acc == 2:
            print("Amount", c, "deposited to Savings Account")
        else:
            print("Invalid account selection")

    # Loan
    elif a == 4:
        print("Loan facility is currently unavailable")
        print("Please visit your nearest branch")

    else:
        print("Invalid option selected")

else:
    print("Invalid language selection")
