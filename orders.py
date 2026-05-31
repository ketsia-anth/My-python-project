import sqlite3

def create_order(table_number,total):

    conn = sqlite3.connect("restaurant.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO orders(
        table_number,
        total,
        status
        )
        VALUES (?,?,?)
        """,
        (table_number,total,"Новый")
    )

    conn.commit()
    conn.close()