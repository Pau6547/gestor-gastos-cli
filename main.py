import json
import os
if not os.path.exists("data.json"):
    with open("data.json", "w") as file:
        json.dump([], file)
torta = 1


def save_data():
    with open("data.json", "w") as file:
        json.dump(lista, file, indent=2)


def load_data():
    with open("data.json", "r") as file:
        return json.load(file)

lista = load_data()

def ask_amount(amount):
    while True:
        try:            
            value = float(input(f"Enter {amount}: "))
            if value <0:
                print("Error: Please enter a positive number.")
            else:
                return value
        except ValueError:
            print("Error: Please enter a valid number.")


def view_records():
    if not lista:
        print("No records to display.")
    else:
        for i, item in enumerate(lista):
            print(f"{i + 1}. {item['Type']}: ${item['Value']} - {item['Justification']}")

def new_value(tipo):
    if tipo == "i":
        value = ask_amount("income")
        justification = input("Enter justification: ")
        lista.append({"Value": value, "Type": "Income", "Justification": justification})
    elif tipo == "e":
        value = ask_amount("expense")
        justification = input("Enter justification: ")
        lista.append({"Value": value, "Type": "Expense", "Justification": justification})
    save_data()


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

def delete_record():
    view_records()
    while True:
        try:
            select = int(input("Enter the number of the record to delete: "))
            if select < 1 or select > len(lista):
                print("Invalid selection. Please try again.")
            else:
                deleted_record = lista.pop(select - 1)
                return deleted_record
        except ValueError:
            print("Invalid input. Please enter a number.")

while torta == 1:
    choose = input("income, expense, delete, view or quit? (i/e/d/v/q): ")
    if choose == "i":
        new_value("i")
    elif choose == "e": 
        new_value("e")
    elif choose == "v":
        view_records()
        calculate()
    elif choose == "d":
        if not lista:
            print("No records to delete.")
        else:
            deleted_record = delete_record()
            print(f"Record deleted: {deleted_record['Justification']}")
            save_data()
    elif choose == "q":
        save_data()
        torta = 0
    else:
        print("Invalid input. Please try again.")
    