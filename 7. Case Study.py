import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# Create tables
cur.execute("CREATE TABLE customers(customer_id INTEGER, name TEXT, city TEXT)")
cur.execute("CREATE TABLE orders(order_id INTEGER, customer_id INTEGER, order_date TEXT, amount REAL)")
cur.execute("CREATE TABLE products(product_id INTEGER, product_name TEXT, price REAL)")
cur.execute("CREATE TABLE order_items(order_id INTEGER, product_id INTEGER, quantity INTEGER)")

# Sample data
cur.executemany("INSERT INTO customers VALUES (?,?,?)", [
    (1,"Amit","Surat"),
    (2,"Priya","Vadodara"),
    (3,"Rahul","Ahmedabad"),
    (4,"Neha","Surat")
])

cur.executemany("INSERT INTO orders VALUES (?,?,?,?)", [
    (101,1,"2026-01-10",25000),
    (102,1,"2026-02-15",30000),
    (103,2,"2026-02-20",15000),
    (104,3,"2026-03-05",45000)
])

cur.executemany("INSERT INTO products VALUES (?,?,?)", [
    (1,"Laptop",50000),
    (2,"Mouse",500),
    (3,"Keyboard",1000)
])

cur.executemany("INSERT INTO order_items VALUES (?,?,?)", [
    (101,1,1),
    (101,2,2),
    (102,2,5),
    (103,3,3),
    (104,1,1),
    (104,3,2)
])

conn.commit()

queries = {
    "1. Total orders per customer":
    """
    SELECT c.name, COUNT(o.order_id)
    FROM customers c
    LEFT JOIN orders o ON c.customer_id=o.customer_id
    GROUP BY c.customer_id;
    """,

    "2. Customers who never placed an order":
    """
    SELECT c.name
    FROM customers c
    LEFT JOIN orders o ON c.customer_id=o.customer_id
    WHERE o.order_id IS NULL;
    """,

    "3. Highest selling product":
    """
    SELECT p.product_name, SUM(oi.quantity) AS total_sold
    FROM products p
    JOIN order_items oi ON p.product_id=oi.product_id
    GROUP BY p.product_id
    ORDER BY total_sold DESC
    LIMIT 1;
    """,

    "4. Monthly sales report":
    """
    SELECT substr(order_date,1,7) AS month, SUM(amount)
    FROM orders
    GROUP BY month;
    """,

    "5. Customers with total purchase > 50000":
    """
    SELECT c.name, SUM(o.amount) AS total_purchase
    FROM customers c
    JOIN orders o ON c.customer_id=o.customer_id
    GROUP BY c.customer_id
    HAVING total_purchase > 50000;
    """,

    "6. Top 3 cities by revenue":
    """
    SELECT c.city, SUM(o.amount) AS revenue
    FROM customers c
    JOIN orders o ON c.customer_id=o.customer_id
    GROUP BY c.city
    ORDER BY revenue DESC
    LIMIT 3;
    """
}

for title, q in queries.items():
    print(f"\n{title}")
    print("-"*len(title))
    cur.execute(q)
    for row in cur.fetchall():
        print(row)

conn.close()
