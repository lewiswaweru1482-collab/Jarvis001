"""
provides a central interface for database operation
"""
import sqlite3

from database.connection import create_connection

class databasemanager:
    """
    manage database connection anad operations
    """
    def _init_(self):
        self.connection = None

    def connect(self) -> sqlite3.connection:
        """"
        opens a adatabase connection.
        """
        if self.connection is None:
           self.connection =create_connection()
           
        return self.connection

    def close(self) -> None:
        """
        This closes the Database connection
        """

        if self.connection:
            self.connection.close()
            self.connection = None

    def execute(
            self,
            query: str,
            parameters : tuple =()
    ):
        """
        execute sql query
        """

        connection = self.connect()

        cursor = connection.cursor()

        cursor.execute(
            query,
            parameters
        )

        connection.commit()

        return cursor


    def fetch_one(
            self,
            query: str ,
            parameters : tuple = ()
        
    ):

        """
        execute a query and returns one result.
        """
        cursor = self.execute(
            query,
            parameters
        )
        return cursor.fetchone()


    def fetch_all(
            self,
            query : str,
            parameters : tuple = ()
    ):
        """
        excecute a query and returns all results
        """
        cursor = self.execute(
            query,
            parameters
        )

        return cursor.fetchall()
