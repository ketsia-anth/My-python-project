import sqlite3

def add_product(product, quantity):

    conn = sqlite3.connect("restaurant.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO inventory(
        product_name,
        quantity
        )
        VALUES (?,?)
        """,
        (product,quantity)
    )

    conn.commit()
    conn.close()
    add_product("Сыр", 20)
    add_product("Мясо", 15)
    add_product("Помидоры", 30)