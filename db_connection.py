
import os
import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        password = os.getenv("INVENTORY_DB_PASSWORD")

        if not password:
            raise RuntimeError(
                "Database password environment variable is not configured."
            )

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=password,
            database="inventory_management"
        )

        if connection.is_connected():
            print("Database connection successful!")
            return connection

        connection.close()
        return None

    except Error as error:
        print("Database connection error:", error)
        return None


if __name__ == "__main__":
    connection = get_connection()

    if connection:
        print("Connected database:", connection.database)
        connection.close()
        print("Database connection closed.")
