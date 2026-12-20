"""
main application controller for jarvis001
"""
from .engine import Engine
from .lifecycle import LifecycleManager
from .dependancy import Dependencycontainer
from .event_bus import EventBus
from .task_manager import Taskmanger
class Application:
    """
    This controls the strurtup, runtime,lifecycle and shiting dow of jarvis
    """
    def __init__(self):
        
        self.engine = None
        self.config = None

        self.container=Dependencycontainer()
        self.event_bus = EventBus()
        self.lifecycle = LifecycleManager()
        self.taskmanager = Taskmanger()

        self.running = False

    def initialize(self):
        """
        initializes application components
        """

        print("jarvis initializing.....")
        self.engine= Engine()
        self.container.register("engine", self.engine)
        self.container.register("lifecycle", self.lifecycle)
        self.container.register("event_bus", self.event_bus)
        self.container.register("task_manager", self.taskmanager)
        self.lifecycle.start()

    
          #configuration loading will be added here
          #logger initialization will be added here
          #data base initilization will be added here
          # Engine creation will be added here
    
    def run(self):
        """
        start the appliction runtime
        """
        print("Jarvis is running....")
        self.running =True

        if self.engine:
            self.engine.start()

    def shutdown(self):
        """
        shut's down the application
        """
        print("jarvis001 shutting down ......")
    
        if self.engine:
            self.engine.stop()
            self.lifecycle.stop()

        self.running=False