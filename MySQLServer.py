#!/usr/bin/env python3
"""
MySQLServer.py
Creates the database 'alx_book_store' if it does not exist.
Prints a success message on completion.
"""
import mysql.connector
from mysql.connector import Error

def main():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''  # <-- put your MySQL password here if you have one
        )
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS alx_book_store")
            print("Database 'alx_book_store' created successfully!")
    except Error as e:
        print("Error: Could not connect to MySQL server.")
        print("Details:", e)
    finally:
        try:
            if cursor:
                cursor.close()
        except NameError:
            pass
        try:
            if connection and connection.is_connected():
                connection.close()
        except NameError:
            pass

if __name__ == '__main__':
    main()
