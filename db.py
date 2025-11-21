"""db.py - database connection helper

Edit the connection parameters (HOST, USER, PASSWORD, DATABASE) to match your MySQL setup.
If you intend not to store the password in plaintext, consider using environment variables.
"""
import mysql.connector
from mysql.connector import Error

# --- EDIT THESE --- #
HOST = "localhost"
USER = "root"
PASSWORD = "Khushi@2005"   # set your MySQL root or dedicated user password
DATABASE = "school_management"
# ------------------- #

def get_connection(create_db_if_missing=True):
    """Return a MySQL connection. Optionally attempt to create the database if missing."""
    try:
        conn = mysql.connector.connect(
            host=HOST, user=USER, password=PASSWORD
        )
        if create_db_if_missing:
            cursor = conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")
            cursor.close()
            conn.database = DATABASE
        else:
            conn.database = DATABASE
        return conn
    except Error as e:
        raise RuntimeError(f"Could not connect to MySQL: {e}")