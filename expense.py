# Data storage
data_dic = {}
description_list = []
key = 0

def calculate():
    income = 0
    expenses = 0
    for record in description_list:
        expense_data = record[2]
        for type_, amount in expense_data.items():
            if type_.lower() == 'expense':
                expenses += amount
            elif type_.lower() == 'income':
                income += amount

    balance = income - expenses
    print(f"Total money Spent : {expenses}")
    print(f"Total money Earned: {income}")
    print(f"Balance           : {balance}")

# Welcome message
print()
print("*" * 65)
print("\t**** WELCOME TO EXPENSE TRACKER PROJECT ****")
print("*" * 65)
print()

is_running = True
while is_running:
    print("\nYour Satisfaction is our Priority")
    print("1 → Add Record")
    print("2 → Show All Records")
    print("3 → Show Specific Record")
    print("4 → Summary (Total Income & Expense)")
    print("5 → Exit")

    option = int(input("Choose one to go: "))

    if option == 1:
        date = input("Enter the date (YYYY-MM-DD): ").strip()
        description = input("Enter the description (Lunch): ").strip()
        category = input("Enter the category (Food): ").strip()
        amount = int(input("Enter the amount (1500): "))
        expense_type = input("Enter the type (Expense/Income): ").strip().capitalize()

        # Append record
        description_list.append([description, category, {expense_type: amount}])
        data_dic[key] = date
        key += 1
        print("\n✅ Record added successfully!")

    elif option == 2:
        if not description_list:
            print("\n⚠️ No records yet!")
            continue

        print(f"\n{'SN':<5} | {'DATE':<12} | {'DESCRIPTION':<15} | {'CATEGORY':<10} | {'AMOUNT':<10} | {'TYPE':<10}")
        print("-" * 70)

        for i, (k, date) in enumerate(data_dic.items()):
            desc, category, info = description_list[i]
            for type_, amount in info.items():
                print(f"{i:<5} | {date:<12} | {desc:<15} | {category:<10} | {amount:<10} | {type_:<10}")

        print("-" * 70)
        calculate()

    elif option == 3:
        record_no = int(input("Enter record number: "))
        if record_no in data_dic:
            date = data_dic[record_no]
            desc, category, info = description_list[record_no]
            for type_, amount in info.items():
                print(f"\nDate: {date}\nDescription: {desc}\nCategory: {category}\nAmount: {amount}\nType: {type_}")
        else:
            print("⚠️ Invalid record number!")

    elif option == 4:
        calculate()

    elif option == 5:
        print("\nThank you for using Expense Tracker! 💰")
        is_running = False

    else:
        print("⚠️ Invalid choice! Please try again.")
