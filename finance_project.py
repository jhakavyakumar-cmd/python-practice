import json

print("=== PERSONAL FINANCE MANAGER ===")
print("1. Add Expense")
print("2. View Transactions")
print("3. Search Transactions")
print("4. Financial Summary")
print("5. Add Income")
print("6. Exit")
print("7. Reset")

# Load existing data
try:
    with open("finance.json", "r") as f:
        data = json.load(f)

    c1 = data["expenses"]
    Income = data["income"]

except FileNotFoundError:
    c1 = []
    Income = []

    data = {
        "expenses": c1,
        "income": Income
    }

    with open("finance.json", "w") as f:
        json.dump(data, f, indent=4)


while True:

    choice = int(input("Enter your choice number: "))

    if choice > 7 or choice < 1:
        print("Invalid choice. Please try again.")

    # =========================
    # ADD EXPENSE
    # =========================

    if choice == 1:

        print("== Expense Categories ==")
        print("1. Monthly Food Purchase")
        print("2. Clothes & Personal Grooming")
        print("3. Electricity Bill")
        print("4. Gifts")
        print("5. Travel")
        print("6. Others")

        category = int(input("Enter the category: "))

        if category < 1 or category > 6:
            print("Invalid Number.")

        # Category 1
        if category == 1:

            add_expense = int(input("Enter your expense amount: "))
            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))
            day = int(input("Enter the day(number): "))
            time = input("Enter the time (24-hour format): ")

            c1.append({
                "category": "Monthly Food Purchase",
                "expense": add_expense,
                "year": year,
                "month": month,
                "date": day,
                "time": time
            })

        # Category 2
        if category == 2:

            add_expense = int(input("Enter your expense amount: "))
            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))
            day = int(input("Enter the day(number): "))
            time = input("Enter the time (24-hour format): ")

            c1.append({
                "category": "Clothes & Personal Grooming",
                "expense": add_expense,
                "year": year,
                "month": month,
                "date": day,
                "time": time
            })

        # Category 3
        if category == 3:

            add_expense = int(input("Enter your expense amount: "))
            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))
            day = int(input("Enter the day(number): "))
            time = input("Enter the time (24-hour format): ")

            c1.append({
                "category": "Electricity Bill",
                "expense": add_expense,
                "year": year,
                "month": month,
                "date": day,
                "time": time
            })

        # Category 4
        if category == 4:

            add_expense = int(input("Enter your expense amount: "))
            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))
            day = int(input("Enter the day(number): "))
            time = input("Enter the time (24-hour format): ")

            c1.append({
                "category": "Gifts",
                "expense": add_expense,
                "year": year,
                "month": month,
                "date": day,
                "time": time
            })

        # Category 5
        if category == 5:

            add_expense = int(input("Enter your expense amount: "))
            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))
            day = int(input("Enter the day(number): "))
            time = input("Enter the time (24-hour format): ")

            c1.append({
                "category": "Travel",
                "expense": add_expense,
                "year": year,
                "month": month,
                "date": day,
                "time": time
            })

        # Category 6
        if category == 6:

            add_expense = int(input("Enter your expense amount: "))
            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))
            day = int(input("Enter the day(number): "))
            time = input("Enter the time (24-hour format): ")

            c1.append({
                "category": "Other",
                "expense": add_expense,
                "year": year,
                "month": month,
                "date": day,
                "time": time
            })

        # Save expenses + income
        data = {
            "expenses": c1,
            "income": Income
        }

        with open("finance.json", "w") as f:
            json.dump(data, f, indent=4)

        print("Expense added successfully.")

    # =========================
    # VIEW TRANSACTIONS
    # =========================

    if choice == 2:

        print("\nExpenses:")
        print(c1)

        print("\nIncome:")
        print(Income)

    # =========================
    # SEARCH TRANSACTIONS
    # =========================

    if choice == 3:

        print("== Expense Categories ==")
        print("1. Monthly Food Purchase")
        print("2. Clothes & Personal Grooming")
        print("3. Electricity Bill")
        print("4. Gifts")
        print("5. Travel")
        print("6. Others")

        search = int(input("Enter the category number: "))

        if search == 1:

            for transaction in c1:
                if transaction["category"] == "Monthly Food Purchase":
                    print(transaction)

        if search == 2:

            for transaction in c1:
                if transaction["category"] == "Clothes & Personal Grooming":
                    print(transaction)

        if search == 3:

            for transaction in c1:
                if transaction["category"] == "Electricity Bill":
                    print(transaction)

        if search == 4:

            for transaction in c1:
                if transaction["category"] == "Gifts":
                    print(transaction)

        if search == 5:

            for transaction in c1:
                if transaction["category"] == "Travel":
                    print(transaction)

        if search == 6:

            for transaction in c1:
                if transaction["category"] == "Other":
                    print(transaction)

    # =========================
    # FINANCIAL SUMMARY
    # =========================

    if choice == 4:

    
        print("Options:")
        print("1. See total Expenses")
        print("2. See monthly Expense")
        print("3. See yearly Expense")
        print("4. See average Expense per month for all categories")
        print("5.See total balance")
        print("6. See Last transaction")

        ch = int(input("Enter choice no: "))

        # Total expenses
        if ch == 1:
         total_expense = 0

         for trans in c1:
          total_expense += trans["expense"]

         print("Total expense:", total_expense)
 

        # Monthly expenses
        if ch == 2:

            year = int(input("Enter the year: "))
            month = int(input("Enter the month: "))

            monthly_expense = 0

            for trans in c1:

                if trans["year"] == year and trans["month"] == month:
                    monthly_expense += trans["expense"]

            print("Monthly expense:", monthly_expense)

        # Yearly expenses
        if ch == 3:

            year = int(input("Enter the year: "))

            yearly_expense = 0

            for trans in c1:

                if trans["year"] == year:
                    yearly_expense += trans["expense"]

            print("Yearly expense:", yearly_expense)

        # Average monthly expenses
        if ch == 4:

            total_expense = 0
            months = []

            for trans in c1:

                total_expense += trans["expense"]

                month_year = (trans["year"], trans["month"])

                if month_year not in months:
                    months.append(month_year)

            if len(months) == 0:

                print("No expenses available.")

            else:

                average_expense = total_expense / len(months)

                print(
                    "Average expense per month:",
                    average_expense
                )
        if ch == 5:
            total_expense = 0
            for trans in c1:
             
             total_expense += trans["expense"]
             balance = sum(Income) - total_expense
             print("Balance:",balance)

        if ch == 6:
            print(c1[-1])

    # =========================
    # ADD INCOME
    # =========================

    if choice == 5:

        Inc = int(input("Enter the Amount/Income to be added: "))

        Income.append(Inc)

        total_expense = 0

        for trans in c1:
            total_expense += trans["expense"]

        balance = sum(Income) - total_expense

        data = {
            "expenses": c1,
            "income": Income
        }

        with open("finance.json", "w") as f:
            json.dump(data, f, indent=4)

        print("Income added.")
        print("Balance:", balance)

    if choice == 7:
     a= int(input("Enter the serial no of your added money  to be removed: "))
     Income.pop(a - 1)
     data = {
        "expenses": c1,
        "income": Income
     }
     with open("finance.json", "w") as f:
        json.dump(data, f, indent=4)



    if choice == 6:
      print("Goodbye.")
      break
   

      
   
      
      


   

  