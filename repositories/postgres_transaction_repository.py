from repositories import TransactionRepository
from models import Transaction , TransactionType
from database.connections import get_connection
from utils.exceptions import TransactionNotFoundError

class PostgresTransactionRepository(TransactionRepository):
    def add(self, transaction: Transaction) -> int:
            connection = None
            try:
                #open a connection to the postgresql
                connection = get_connection()

                #ceate a cursor to execute SQL
                with connection.cursor() as cursor:
                    #execute the INSERT query
                    cursor.execute(
                        """  
                        INSERT INTO transactions
                        (amount, category, transaction_type) 
                        VALUES (%s, %s, %s)
                        RETURNING id;
                    """,
                    (
                        transaction.amount,
                        transaction.category,
                        transaction.transaction_type.value
                        ),
                    )
                    new_id = cursor.fetchone()[0]
                    
                    # Commit only after successfully receiving the generated ID
                    connection.commit()

                    #return the id of the newly created transaction
                    return new_id
                
            except Exception:
                if connection is not None:
                    connection.rollback()
                raise
            
            finally:
                if connection is not None:
                    connection.close()


    def get_all(self) -> list[Transaction]:
        connection = None
        try:
            connection = get_connection()
    
            with connection.cursor() as cursor:
                cursor.execute(
                                """
                                SELECT id, amount, category, transaction_type
                                FROM transactions
                                """
                            )
    
                rows = cursor.fetchall()
        
                transactions = []

                for row in rows:
                    transaction_id, amount, category, transaction_type = row
                    
                    
                    
                    transaction = Transaction(
                        transaction_id = transaction_id,
                        amount = amount,
                        category = category,
                        transaction_type = TransactionType(transaction_type)
                    )
                    transactions.append(transaction)
        
                return transactions
        except Exception:
            if connection is not None:
                connection.rollback()
            raise

        finally:
                if connection is not None:
                        connection.close()
    

    def delete(self, transaction_id: int) -> None:
        connection = None
        try:
            connection = get_connection()
    
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM transactions
                    WHERE id = %s
                """,
                (transaction_id,)
            )
                if cursor.rowcount == 0:
                    raise TransactionNotFoundError(f"Transaction with ID {transaction_id} not found.")
                connection.commit()
        except Exception:
            if connection is not None:
                connection.rollback()
            raise

        finally:
            if connection is not None:
                connection.close()
    
    
    def update(self, transaction: Transaction) -> None:
        connection = None
        try:
            connection = get_connection()
    
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE transactions
                    SET
                        amount = %s,
                        category = %s,
                        transaction_type = %s
                    WHERE id = %s
                    """,
                    (
                        transaction.amount,
                        transaction.category,
                        transaction.transaction_type.value,
                        transaction.transaction_id
                    )
                )
                if cursor.rowcount == 0:
                    raise TransactionNotFoundError(f"Transaction with ID {transaction.transaction_id} not found.")
                
                connection.commit()
        except Exception:
            if connection is not None:
                connection.rollback()
            raise

        finally:
            if connection is not None:
                connection.close()