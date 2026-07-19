import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="finance_tracker",
        user = "postgres",
        password = "REMOVED_PASSWORD",
        host = "localhost",
        port = "5432"
    )
