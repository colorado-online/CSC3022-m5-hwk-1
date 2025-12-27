"""
Filename: list_offshores.py
Title: M5_Hwk_1
Description: MySQL Hardening
Author: Colorado Online
Student Name: [Enter your full name here]
"""
import sys
from getpass import getpass
import mysql.connector
from mysql.connector import Error

DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "m5hwk1"           
DB_NAME = "m5hwk1db"     
DB_TABLE = "offshore_accounts"  

password = getpass(f"Enter password for MySQL user '{DB_USER}': ")

conn = None
cursor = None
try:
    conn = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=password,
        database=DB_NAME
    )

    if not conn.is_connected():
        print("Error: Could not establish a connection to MySQL.")
        sys.exit(1)

    cursor = conn.cursor()

    query = f"SELECT * FROM `{DB_TABLE}`;"
    cursor.execute(query)
    rows = cursor.fetchall()

    col_names = [desc[0] for desc in cursor.description]
    print(f"\n{DB_NAME}.{DB_TABLE} — {len(rows)} row(s)\n")
    print(" | ".join(col_names))
    print("-" * (len(" | ".join(col_names)) + 5))

    for row in rows:
        print(" | ".join(str(v) for v in row))

except Error as e:
    print(f"MySQL error: {e}")
    sys.exit(1)

finally:
    if cursor is not None:
        cursor.close()
    if conn is not None and conn.is_connected():
        conn.close()
