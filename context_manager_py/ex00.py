""" Context Managet untuk koneksi database"""


import sqlite3
import pathlib

BASE_DIR = pathlib.Path(__file__).parent
DB_PATH = BASE_DIR.parent / "db" / "users.db"

class DatabaseConnection:
    """ Context Manager untuk koneksi database"""

    def __init__(self, db_path):
        self.db_path = db_path
        self.connection = None

    def __enter__(self):
        self.connection = sqlite3.connect(self.db_path)
        return self.connection

    def __exit__(self, exc_type, exc_value, traceback):
        if self.connection:
            self.connection.close()

    def execute_query(self, query, params=None):
        """Execute a query and return the results."""
        with self.connection:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
