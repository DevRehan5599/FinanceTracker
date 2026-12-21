
from pathlib import Path
import app as finance_app

# Use a separate database for testing
finance_app.DATABASE = Path("test_finance_tracker.db")

# Start with a clean test database
finance_app.DATABASE.unlink(missing_ok=True)

finance_app.initialize_database()

connection = finance_app.get_db_connection()

food_id = connection.execute(
    "SELECT id FROM categories WHERE name = 'Food' AND type = 'expense'"
).fetchone()["id"]

salary_id = connection.execute(
    "SELECT id FROM categories WHERE name = 'Salary' AND type = 'income'"
).fetchone()["id"]

connection.close()

# Add sample transactions
finance_app.add_transaction(
    "income", "50000.00", salary_id, description="Monthly salary"
)

finance_app.add_transaction(
    "expense", "8000.50", food_id, description="Groceries"
)

# Display transaction history
print("\nTRANSACTIONS")

for transaction in finance_app.get_transactions():
    print(dict(transaction))

# Calculate balance
balance = finance_app.calculate_balance()

print("\nCURRENT BALANCE")
print(f"PKR {balance / 100:,.2f}")

assert balance == 4199950
print("Balance test passed!")

# Test invalid amount
try:
    finance_app.add_transaction("expense", "-500", food_id)
except ValueError as error:
    print("Amount validation passed:", error)

# Test invalid transaction type
try:
    finance_app.add_transaction("transfer", "500", food_id)
except ValueError as error:
    print("Type validation passed:", error)


# Test category retrieval
print("\nINCOME CATEGORIES")

for category in finance_app.get_categories("income"):
    print(dict(category))

print("\nEXPENSE CATEGORIES")

for category in finance_app.get_categories("expense"):
    print(dict(category))

assert len(finance_app.get_categories("income")) == 5
assert len(finance_app.get_categories("expense")) == 9

print("\nCategory tests passed!")
