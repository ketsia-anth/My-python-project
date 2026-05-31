import sqlite3

conn = sqlite3.connect("restaurant.db")
cursor = conn.cursor()

cursor.execute(
    "SELECT SUM(total) FROM orders"
)

sales = cursor.fetchone()

print("Ежедневный отчет")
print("Общий доход:", sales[0])

conn.close()