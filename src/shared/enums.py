""" shared enumarations for jarvis001
"""

from enum import Enum, auto

class Applicationstate(Enum):
    """Represents the lifecycle states of the application
    """
    CREATED= auto()
    STARTING= auto()
    RUNNING =auto()
    STOPPING =auto()
    STOPPED =auto()
    