"""
Task management system for jarvis001.
"""
class Taskmanger:
    """create and manages application tasks.
    """

    def __init__(self):
        self.tasks = []

    def add_task(self,task):
        self.tasks.append(task)

    def remove_task(self,task):
        if task in self.tasks:
            self.tasks.remove(task)

    def get_tasks(self):
        return self.tasks