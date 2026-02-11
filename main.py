from database import engine, get_session
from models import Base

from expense import add_expense, update_expense, delete_expense
from reports import category_report
from budget import set_budget, check_budget
from search import search_by_date, search_all_expenses

Base.metadata.create_all(engine)

# print(get_session())

def menu():
    print("""
===== FINTRACK PRO =====
1. Add Expense
2. Update Expense
3. Delete Expense
4. Search Expense by Date
5. Search All Expenses
6. Category Report
7. Set Monthly Budget
8. Check Budget
9. Exit
""")

while True:
    menu()
    choice = input("Choose option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        update_expense()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        search_by_date()
    elif choice == "5":
        search_all_expenses()
    elif choice == "6":
        category_report()
    elif choice == "7":
        set_budget()
    elif choice == "8":
        check_budget()
    elif choice == "9":
        print("Exiting FinTrack Pro")
        break
    else:
        print("Invalid choice")
