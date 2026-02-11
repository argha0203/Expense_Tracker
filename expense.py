from database import get_session
from models import Expense, Category

def add_expense():
    session = get_session()
    title = input("Title: ")
    amount = float(input("Amount: "))
    date = input("Date (YYYY-MM-DD): ")
    category_name = input("Category: ")

    category = session.query(Category).filter_by(name=category_name).first()
    
    if not category:
        category = Category(name=category_name)
        session.add(category)
        session.commit()

    expense = Expense(
        title=title,
        amount=amount,
        date=date,
        category_id=category.id
    )
    session.add(expense)
    session.commit()
    print("Expense added successfully")

def update_expense():
    session = get_session()
    expense_id = int(input("Expense ID to update: "))
    expense = session.query(Expense).get(expense_id)

    if not expense:
        print("Expense not found")
        return

    expense.title = input("New Title: ")
    expense.amount = float(input("New Amount: "))
    session.commit()
    print("Expense updated")

def delete_expense():
    session = get_session()
    expense_id = int(input("Expense ID to delete: "))
    expense = session.query(Expense).get(expense_id)

    if not expense:
        print("Expense not found")
        return

    session.delete(expense)
    session.commit()
    print("Expense deleted")
