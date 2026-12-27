"""
Database models for jarvis001
"""
from dataclasses import dataclass

@dataclass
class usersettings:
    username: str
    theme : str
    language:str

@dataclass
class memory :
    title: str
    content: str
    language: str

@dataclass
class Task:
    title: str
    completed : bool
    due_date : str | None 

@dataclass
class plugin:
    name: str
    enabled: bool 
    version: str 

@dataclass
class conversation:
    role: str
    message: str
    timestamp : str

    