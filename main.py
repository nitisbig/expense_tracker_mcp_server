from fastmcp import FastMCP
from datetime import date
from db import Transaction, Session

mcp = FastMCP('Expense Tracker')

@mcp.tool
def create_expense(name, date, amount, note=''):
    '''Add new entry to database'''
    with Session() as session:
        write_expense = Transaction(
            name = name,
            date = date,
            amount = amount,
            notes = note
        )
        session.add(write_expense)
        session.commit()
        return "Expense created successfully."

@mcp.tool
def get_all_expenses():
    """Retrieves all transactions from the database."""
    with Session() as session:
        results = session.query(Transaction).all()
        return [
            {"id": t.id, "name": t.name, "date": str(t.date), "amount": t.amount, "notes": t.notes}
            for t in results
        ]

if __name__ == '__main__':
    from db import Base, engine
    Base.metadata.create_all(engine)
    mcp.run()
