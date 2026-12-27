"""
This module creates required database tables 
"""
from database.manager import databasemanager

class migrationmanger:
   """
   creates and updates the database schema
   """

def _init_(self):
      self.database =databasemanager()


def migrate(self) -> None:
   """
   Runs all database migrations. 
   """
   self.create_settings_table()
   self.create_memories_table()
   self.create_tasks_table()
   self.create_plugins_table()
   self.create_conversation_table()

def create_settings_table(self) -> None:
    self.database.excute(
        """
         CREATE TABLE IF NOT EXIST settings
         (
         id INTEGER PRIMARY KEY AUTOINCREMENT,
         username TEXT ,
         theme TEXT,
         language TEXT 
         )
         """
    )
def create_settings_table(self) -> None:      
    self.database.execute(
        """"
        CREATE TABLE IF NOT EXIST memories
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT,
        created_at TEXT
        )"""
    )

def create_tasks_table(self) -> None:
    self.database.execute(
        """
         CREATE IF NOT EXIST tasks
         (
         id INTEGER PRIMARY KET AUTOINCREMENT,
         title TEXT,
         completed INTEGER,
         due_date TEXT
         )
         """
    )

def create_plugin_table(self) -> None:
    
    self.database.execute(
        """
         CREATE IF NOT EXIST plugins
         (
         id INTEGER PRIMARY KET AUTOINCREMENT,
         name TEXT,
         enabled INTEGER,
         version TEXT
         )
         """
    )

def create_conversation_table(self) -> None:
        self.database.execute(
        """
         CREATE IF NOT EXIST conversations
         (
         id INTEGER PRIMARY KET AUTOINCREMENT,
         role TEXT,
         message INTEGER,
         timestamp TEXT
         )
         """
    )

