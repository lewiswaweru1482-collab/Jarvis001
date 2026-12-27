"""
Infrastructure package for Jarvis001.

This package provides shared infrastructure services used throughout
the application, including logging, exception handling, filesystem
utilities, and system monitoring.
"""

from .logger import logger

from .exceptions import (
    JarvisError,
    ConfigurationError,
    DatabaseError,
    FileSystemError,
    AIError,
    PluginError,
    SecurityError,
    MemoryManagerError,
    AutomationError,
)

from .filesystem import (
    ensure_directory,
    file_exists,
    directory_exists,
    read_text,
    write_text,
    copy_file,
    move_file,
    delete_file,
    list_files,
)

from .monitoring import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_battery_information,
    get_platform_information,
    get_python_information,
    get_process_information,
    get_uptime,
    get_system_information,
)

__all__ = [
    # Logger
    "logger",

    # Exceptions
    "JarvisError",
    "ConfigurationError",
    "DatabaseError",
    "FileSystemError",
    "AIError",
    "PluginError",
    "SecurityError",
    "MemoryManagerError",
    "AutomationError",

    # Filesystem
    "ensure_directory",
    "file_exists",
    "directory_exists",
    "read_text",
    "write_text",
    "copy_file",
    "move_file",
    "delete_file",
    "list_files",

    # Monitoring
    "get_cpu_usage",
    "get_memory_usage",
    "get_disk_usage",
    "get_battery_information",
    "get_platform_information",
    "get_python_information",
    "get_process_information",
    "get_uptime",
    "get_system_information",
]