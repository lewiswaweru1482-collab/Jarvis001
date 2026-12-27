"""
This module defines the application's custom exceptions hierarchy. All exceptions should inherit from the base exception class defined hierarchy.
All application-specific exceptions should inherit from jarvisError.
"""

class JarvisError(Exception):
    """Base class for all exceptions in the application."""
    pass
class configurationError(JarvisError):
    """Exception raised when there is an error in the configuration."""
    pass
class databaseError(JarvisError):
    """Exception raised when there is an error related to the database."""
    pass
class filesystemError(JarvisError):
    """Exception raised when there is an error related to the file system."""
    pass
class AIError(JarvisError):
    """Exception raised when there is an error related to AI processing."""
    pass
class pluginError(JarvisError):
    """Exception raised when there is an error related to plugins."""
    pass
class securityError(JarvisError):
    """Exception raised when there is a security-related error."""
    pass
class memorymanagerError(JarvisError):
    """Exception raised when there is a memory-related error."""
    pass
class AutomationError(JarvisError):
    """Exception raised when there is an error related to automation."""
    pass
class networkError(JarvisError):
    """Exception raised when there is a network-related error."""
    pass
class apiError(JarvisError):
    """Exception raised when there is an error related to API calls."""
    pass
class userInputError(JarvisError):
    """Exception raised when there is an error related to user input."""
    pass