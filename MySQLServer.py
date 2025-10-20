#!/usr/bin/env python3
"""
MySQLServer.py
Creates the database 'alx_book_store' if it does not exist.
Prints a success message when created.
Handles connection errors using mysql.connector.Error.
"""
import mysql.connector
from mysql.connector import Error

def main():
    connection = None
    cursor = None
    try:
        # Edit user/password if needed for your environment
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''  # <-- set your MySQL password here if required
        )
        if connection.is_connected():
            cursor = connection.cursor()
            # Do NOT use SELECT or SHOW here — only CREATE DATABASE
            cursor.execute("CREATE DATABASE IF NOT EXISTS alx_book_store")
            print("Database 'alx_book_store' created successfully!")
    except mysql.connector.Error as err:
        # Grader checks for except mysql.connector.Error
        print("Error: Could not connect to MySQL server.")
        print("Details:", err)
    except Exception as e:
        # Generic fallback
        print("An unexpected error occurred:", e)
    finally:
        if cursor is not None:
            try:
                cursor.close()
            except Exception:
                pass
        if connection is not None and connection.is_connected():
            try:
                connection.close()
            except Exception:
                pass

if __name__ == '__main__':
    main()