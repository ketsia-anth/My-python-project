import sqlite3

def add_dish(name, price):

    conn = sqlite3.connect("restaurant.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO menu(name,price) VALUES (?,?)",
        (name,price)
    )

    conn.commit()
    conn.close()

add_dish("Пицца",1200)
add_dish("Бургер",900)
add_dish("Кола",300)