"""
converts database record into application model 
"""

from database.manager import databasemanager
from database.models import(
    usersettings,
    memory,
    Task,
    plugin,
    conversation

)


class Repository:
    """
    main Database repository.
    """
def _init_ (self):
    self.database = databasemanager()


#user settings
def save_settings(
        self,
        settings: usersettings
) -> None :
    """
    save user settings. 
    """

    self.database.execute(
        """
          INSERT INTO settings
          (
          username,
          theme,
          language
          )
          VALUES (?,?,?)
          """,
          (
          settings.username,
          settings.theme,
          settings.language
          )
    )
def get_settings(self):
        """
        retrive user setings.
        """
        row = self.database.fetch_one(
            """
                SELECT
                username,
                theme,
                language
                FROM settings
                LIMIT 1
                """
        )
        if row is None:
            return None
        return usersettings(
            username = row[0],
            theme = row [1],
            language = row[2]
        )

#memeory
def save_memory(
          self,
          memory: memory
) -> None:
     """
     saves a memory.
     """
     self.dtabase.execute(
          """
           INSERT INTO  memories
           (
           title,
           content,
           created_at
           )
           VALUES(?,?,?)
           """,
           (
                memory.title,
                memory.content,
                memory.created_at,
           )
        )
def get_memories(self):
     """
    Returns and retrives all memories.
     """  
     rows = self.database.fetch_all(
        """
         SELECT 
         title,
         content,
         created_at
         FROM memories
        """
         
    )

     return[
        memory(
               title =row[0],
               content=row[1],
               created_at=row[2]
          )
          for row in rows
     ]

#tasks

def save_tasks(
          self,
          task: Task
       ) -> None:
       """
       save as task.
       """
       self.database.excecute(
            """
             INSERT INTO tasks.
             (
             title,
             completed,
             due_date
             )
             values(?,?,?)
             """,
             (
             task.title,
             task.completed,
             task.due_date,
       )
       )

def get_tasks(self):
     """
     Retrives tasks.
     """

     rows = self.database.fetch_all(
          """
         SELECT 
           title,
            completed,
             due_date 
         FROM tasks
         """
     )
     return[
          Task(
            title = row[0],
            completed=row[1],
            due_date=row[2],
          )
          for row in rows
     ]

#plugin

def get_plugin(self):
     """
     Retrives all the plugins.
     """

     rows = self.database.fetch_all(
          """
          SELECT
            name,
            enebled,
            version
         FROM plugin
           """
     )
     return[
          plugin(
               name= row[0],
               enebled= row[1],
               version=row[2],
          )
          for row in rows
     ]

#conversation
def save_messages(
          self,
          conversation: conversation
) ->None:
     """
     saves conversation history.
     """
     self.database.execute(
          """
        INSERT INTO convdersations 
        (
        role,
        message,
        timestamp
        )
        Values(?,?,?)
        """,
        (
             conversation.role,
             conversation.message,
             conversation.timestamp,
        )
     )
def get_conversation_history(self):
          """
          Retrives conversation history.
          """
          rows = self.database.fetch_all(
               """
               SELECT
               role,
               message,
               timestamp
               FROM conversations
               """
          )

          return[
               conversation(
                    role =row[0],
                    message=row[1],
                    timestamp =row[2],
               )

               for row in rows
          ]
