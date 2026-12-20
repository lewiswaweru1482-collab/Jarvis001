class Task:
    """Represents a jarvis task:
    """

    def _init_(self,name,description=None):

       self.name= name
       self.description= description
       self.status ="PENDING"

    def complete(self):
        self.status="CREATED"