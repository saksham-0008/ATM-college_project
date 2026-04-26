Balance = 100000.0
pin = "1234"
transactions = {}
transactions_history=[]

def verify():
    mauke=3
    while mauke>0:
        Uin=input("Pin Daal: ")
        if Uin==pin:
            return True
        else:
            print("Tu thoda sa Bhen ka Bhai h kya? ")
            mauke-=1
    print("3 baar galat ho gya. CHOR saale")
    return False

def balance():
    print("\n"+"="*50)
    print("                    BALANCE")
    print("="*50)
    if verify():
        print("BALANCE: ", Balance)
    else:
        print("\n•Pahle PIN sahi se daal fir balance dekhio")
        atm()

def withdraw():
    global Balance
    print("\n"+"="*50)
    print("                    Paise Nikal")
    print("="*50)
    if verify():
        print("BALANCE: ", Balance)
        amount=float(input("Kitne nikalne h ? "))
        if amount <= 0:
            print("Yeh Garib, iski jai ho")
        elif amount > Balance:
            print("O Garib, Aukat mein")
        else:
            Balance -= amount
            current_withdraw= {
                "Type": "Withdraw",
                "Amount": amount,
                "New Balance": Balance
            }
            transactions_history.append(current_withdraw)
            print("Nikal gaye ", amount, "| Naya Balance:", Balance)

    else:
        print("\n•Pahle PIN sahi se daal fir Paise nikalio")
        atm()

def deposit():
    global Balance
    print("\n"+"="*50)
    print("                    Paise Daal")
    print("="*50)
    if verify():
        print("BALANCE: ", Balance)
        amount=float(input("Kitne Daalne h ? "))
        if amount <= 0:
            print("Yeh Garib, iski jai ho")
        else:
            Balance += amount
            current_deposit= {
                "Type": "Deposit",
                "Amount": amount,
                "New Balance": Balance
            }
            transactions_history.append(current_deposit)
            print("Daale gaye ", amount, "| Naya Balance:", Balance)

    else:
        print("\n•Pahle PIN sahi se daal fir Paise nikalio")
        atm()

def state():
    print("\n"+"="*50)
    print("                    STATEMENT")
    print("="*50)
    if verify():
        print(transactions_history)

    else:
        print("\n•Pahle PIN sahi se daal fir Paise nikalio")
        atm()


def atm():
    print("="*30+"\n       WELCOME TO PyATM\n"+ "="*30)
    while True:
        print("\n┌─────────────────────────────┐")
        print("│         MAIN MENU           │")
        print("├─────────────────────────────┤")
        print("│  1. Balance Dekho           │")
        print("│  2. Pasie Nikalo            │")
        print("│  3. Paise Jma Karo          │")
        print("│  4. Statement               │")
        print("│  5. Kaam Khatam             │")
        print("└─────────────────────────────┘")

        choice = int(input("Kya karna hai? "))
        if 1 <= choice <= 5:
            if   choice == 1: balance()
            elif choice == 2: withdraw()
            elif choice == 3: deposit()
            elif choice == 4: state()
            elif choice == 5:
                print("\n  Dhanyawaad! Phir mat aana ")
                break
        else:
            print("• Tu thoda sa bhen ka bhai h kya")

atm()