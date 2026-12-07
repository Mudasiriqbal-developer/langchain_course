import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parent / "SalesDB" / "sales.db"

ORDERS = (
    ("John Doe", "Laptop", 1, 1000.00, 1000.00),
    ("Jane Smith", "Smartphone", 2, 500.00, 1000.00),
    ("Bob Johnson", "Tablet", 3, 200.00, 600.00),
)


def recreate_database() -> None:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS orders")
        cursor.execute(
            """
            CREATE TABLE orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                product_name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL,
                total REAL NOT NULL
            )
            """
        )
        cursor.executemany(
            """
            INSERT INTO orders (customer_name, product_name, quantity, price, total)
            VALUES (?, ?, ?, ?, ?)
            """,
            ORDERS,
        )


if __name__ == "__main__":
    recreate_database()
