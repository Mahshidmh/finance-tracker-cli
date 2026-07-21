from .connections import get_connection

connection = None

try:
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO transactions (amount, category, transaction_type)
        VALUES (%s, %s, %s)
        """,
    (500.00, "Gift", "income")
)

    connection.commit()
    
    cursor.execute("SELECT * FROM transactions;")
    
    rows = cursor.fetchall()

    print(rows)

finally:
    if connection is not None:
        connection.close()