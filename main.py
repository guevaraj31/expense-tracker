import json
import os

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4, ensure_ascii=False)


def add_expense(expenses):
    description = input("Descripción: ")
    amount = float(input("Valor: "))

    expense = {
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Gasto registrado correctamente.\n")


def show_expenses(expenses):
    if not expenses:
        print("No hay gastos registrados.\n")
        return

    print("\nLista de gastos:")
    print("-" * 30)

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['description']} - ${expense['amount']:.2f}"
        )

    print()


def total_expenses(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal gastado: ${total:.2f}\n")


def menu():
    expenses = load_expenses()

    while True:
        print("==== GESTOR DE GASTOS ====")
        print("1. Agregar gasto")
        print("2. Ver gastos")
        print("3. Ver total")
        print("4. Salir")

        option = input("Seleccione una opción: ")

        if option == "1":
            add_expense(expenses)
        elif option == "2":
            show_expenses(expenses)
        elif option == "3":
            total_expenses(expenses)
        elif option == "4":
            print("Hasta luego.")
            break
        else:
            print("Opción inválida.\n")


if __name__ == "__main__":
    menu()