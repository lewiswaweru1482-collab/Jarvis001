""" 
This module handles creating and closing sql database conections
"""

import sqlite3
from pathlib import Path
from config.paths import DATABASE_DIR

#Database file location
DATABASE_FILE =DATABASE_DIR / "jarvis001.db"


def create_connection() -> sqlite3.connection:
    """
    create and returns database connection
    """
    DATABASE_DIR.mkdir(
        parent= True,
        exist_ok = True
    )
    connection = sqlite3.connect(
        DATABASE_FILE
    )

    return connection

def close_connection( 
         connection: sqlite3.connection) -> None:

    """
    closes a database connection safely
    """

    if connection:
        connection.close()


        