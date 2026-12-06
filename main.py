lista = []
torta = 1


def new_value(tipo):
    if tipo == "i":
        value = float(input("Enter income: "))
        justification = input("Enter justification: ")
        lista.append({"Value": value, "Type": "Income", "Justification": justification})
    elif tipo == "e":
        value = float(input("Enter expense: "))
        justification = input("Enter justification: ")
        lista.append({"Value": value, "Type": "Expense", "Justification": justification})


def calculate():
    total_income = 0
    total_expense = 0
    for item in lista:
        if item["Type"] == "Income":
            total_income += item["Value"]
        elif item["Type"] == "Expense":
            total_expense += item["Value"]
    balance = total_income - total_expense
    print(f"Total Income: ${total_income}")
    print(f"Total Expense: ${total_expense}")
    print(f"Balance: ${balance}")

    
while torta == 1:
    choose = input("income, expense, view or quit? (i/e/v/q): ")
    if choose == "i":
        new_value("i")
    elif choose == "e": 
        new_value("e")
    elif choose == "v":
        if not lista:
            print("No records to display.")
        else:
            for item in lista:
                print(f"{item["Type"]}: ${item["Value"]} - {item["Justification"]}")
            calculate()
    elif choose == "q":
        torta = 0
    else:
        print("Invalid input. Please try again.")
    