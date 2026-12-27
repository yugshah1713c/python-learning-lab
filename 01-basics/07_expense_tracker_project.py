# Problem Statement: CLI Expense Tracker

# Build a simple menu-driven command-line program to track daily expenses in memory.
# Each expense should be stored as a dictionary containing a title, category, and amount,
# kept inside a single list.

# The program should support the following features:
# 1. Add an expense: Prompt the user for an item name, category, and amount. Ensure
#    the title and category are not empty (normalize the category to lowercase), and
#    validate that the amount is a positive integer.
# 2. View total spent: Calculate and display the sum of all recorded expenses.
# 3. Filter by category: Ask the user for a category and display the total amount
#    spent in that specific category.
# 4. View unique categories: Display all distinct categories entered so far.
# 5. Exit: Allow the user to quit the program cleanly via the menu.

# The menu should loop continuously and handle invalid menu selections or non-integer
# inputs gracefully without crashing.


def Add_expense(expenses:list[dict]) -> None:
    title = ""
    category = ""
    while not title or not category:
        print("enter valid title or category")
        title = input("enter the name of the item: ").strip()
        category = input("enter the category of the item: ").strip()

    category = category.strip().lower()

    amount =0
    
    while amount <= 0:
        try:
            amount = int(input("enter the amount of the item: "))
        except ValueError:
            print("the amount should be integer")
            continue


    expense_dict = {
        "title" : title,
        "category" : category,
        "amount" : amount
    }


    expenses.append(expense_dict)
    print(f"expense for {title} is saved successfully 👍")



def get_total(expenses : list[dict]) -> None:
    total = 0   
    for expense in expenses:
        total = total + expense['amount']
    print(total)




def filter_by_category(expenses : list[dict]) -> None:
    category = input("which category you wanna check")
    category = category.strip().lower()

    filtered_cat = [expense['amount'] for expense in expenses if expense["category"].lower() == category]
    print(sum(filtered_cat))




def unique_cats(expenses : list[dict]) -> None:
    cat_list = {cat["category"] for cat in expenses}
    print(cat_list)



expenses = []



while True:

    print("select 1 for adding expense\n")
    print("select 2 for getting total expense\n")
    print("select 3 for get expense by category\n")
    print("select 4 to see unique categories\n")
    print("select 5 for exit ☺️☺️☺️\n")

    try:
        option = int(input("enter your option"))
    except ValueError:
        print("enter valid integer input")
        continue

    if option == 1:
        Add_expense(expenses)
        print("\n")


    elif option == 2:
        get_total(expenses)
        print("\n")


    elif option == 3:
        filter_by_category(expenses)
        print("\n")


    elif option == 4:
        unique_cats(expenses)
        print("\n")

        
    elif option == 5:
        print("thanks for visiting will meet soon")
        break

    else:
        print("enter from 1 to 5 only")


