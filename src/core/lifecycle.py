"""
Application lifecycle managment for jarvis001
"""
from ..shared.enums import Applicationstate

class LifecycleManager:
    """
    Manages application status
    """
    
    def __init__(self):
       self.state = Applicationstate.CREATED
    

    def start(self):
        print("STARTING.....")
        self.state= Applicationstate.RUNNING

    def stop(self):
        print("Stipping.....")
        self.state = Applicationstate.STOPPED


    def get_state(self):

        return self.state


lifecylemanager = LifecycleManager

    
    



    