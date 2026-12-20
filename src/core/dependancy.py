"""
Depedancy management system for jarvis 001
"""
class Dependencycontainer:
    """
    stores and provide Shared application services
    """

    def __init__(self):
        self.services = {}

    def register(self,name,service):
        if name in self.services:
            raise ValueError(f"service'{name}' is already registered.")
        self.services[name] = service

    def get(self,name):
        if name not in self.services:
            raise ValueError(f"service '{name}' is not registered.")
        return self.services.get(name)
    
    