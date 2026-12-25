
amount = 500000

while True:

    print("------Umair's ATM------")
    print("1.CASH WITHDRAWAL")
    print("2.CASH DEPOSIT")
    print("3.TOTAL AMOUNT")
    print("4.EXIT")

    choice = int(input("ENTER YOUR CHOICE: "))

    if choice == 1:
        wamount = int(input("ENTER WITHDRAWAL AMOUNT:"))
        if wamount > 0 and wamount <= amount:
            amount = amount - wamount
            print(f"AMOUNT WITHDRAWAL SUCCESSFULLY {amount}")
            print("PLEASE COLLECT YOUR SLIP")
            print("THANK YOU")
        else:
            print("INSUFFICIENT BALANCE")

    elif choice == 2:
        damount = int(input("ENTER DEPOSIT AMOUNT:"))
        if damount > 0:
            amount = amount + damount
            print(f"AMOUNT DEPOSITED SUCCESSFULLY {amount}")
            print("PLEASE COLLECT YOUR SLIP")
            print("THANK YOU")
        else:
            print("INVALID DEPOSIT AMOUNT")

    elif choice == 3:
        print(f"YOUR TOTAL AMOUNT IS {amount}")

    elif choice == 4:
        print("THANK YOU")
        break

    else:
        print("INVALID CHOICE")
