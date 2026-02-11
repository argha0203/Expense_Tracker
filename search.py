from database import engine
from sqlalchemy import text

def search_by_date():
    date = input("Enter date (YYYY-MM-DD): ")

    query = text("""
        SELECT id, title, amount
        FROM expenses
        WHERE date = :date
    """)

    with engine.connect() as conn:
        result = conn.execute(query, {"date": date})
        print("\n Expenses on", date)
        for row in result:
            print(f"{row[0]} - {row[1]} - ₹{row[2]}")


def search_all_expenses():
    query = text("""
        SELECT id, title, amount, date
        FROM expenses
        ORDER BY date DESC
    """)

    with engine.connect() as conn:
        result = conn.execute(query)
        print("\n All Expenses")
        for row in result:
            print(f"{row[0]} - {row[1]} - ₹{row[2]} - {row[3]}")