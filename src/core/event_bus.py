"""
Event bus for jarvis001.
"""
class EventBus:
    """
    Handles communication between application modules 
    """
    def __init__(self):
        self.listeners = {}

    def subscribe(self,event_name,callback):
        if event_name not in self.listeners:
            self.listeners[event_name]=[]
        self.listeners[event_name].append(callback)

    def publish(self,event_name, data=None):
        callbacks =self.listeners.get(event_name, [])

        for callback in callbacks:
            callback(data)
            