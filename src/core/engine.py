"""
This module keeps jarvis001 operating while it is running.
"""

class Engine:
    """
    Contain the main Runtime loop for Jarvis001
    """

    def __init__(self):
        self.running = False

    def start(self):
        """
        start the application
        """
        print("Jarvis001 starting....")
        self.running = True

        self.run()

    def run(self):
        """
        Main engine running.
        """
        print("Engine running...")

        while self.running:
            #process events
            #Execute tasks
            #update services
            break
    def stop(self):
        """
        Stops the engine.
        """
        print("Engine stopping")
        self.running=False
        
    