"""
Default configuration values for Jarvis001.

This module defines the application's default configuration values.
These constants act as the baseline configuration and may be overridden
later by environment variables or user configuration files.
"""

from typing import Final
import logging


# Application
APP_ID: Final[str] = "jarvis001"
APP_NAME: Final[str] = "Jarvis001"
VERSION: Final[str] = "0.1.0"
AUTHOR: Final[str] = "Lewis Waweru"
COMPANY: Final[str] = "Jarvis001 Project"


# Window
WINDOW_TITLE: Final[str] = APP_NAME
WINDOW_WIDTH: Final[int] = 1280
WINDOW_HEIGHT: Final[int] = 720
WINDOW_MIN_WIDTH: Final[int] = 800
WINDOW_MIN_HEIGHT: Final[int] = 600


# User Interface
DEFAULT_THEME: Final[str] = "dark"
DEFAULT_FONT: Final[str] = "Segoe UI"
DEFAULT_FONT_SIZE: Final[int] = 11


# Localization
DEFAULT_LANGUAGE: Final[str] = "en"
DEFAULT_LOCALE: Final[str] = "en_US"
DEFAULT_TIMEZONE: Final[str] = "Africa/Nairobi"
DEFAULT_DATE_FORMAT: Final[str] = "%Y-%m-%d"
DEFAULT_TIME_FORMAT: Final[str] = "%H:%M:%S"
DEFAULT_ENCODING: Final[str] = "utf-8"


# Logging
LOG_LEVEL: Final[str] = "DEBUG"
LOG_FILE_NAME: Final[str] = "jarvis001.log"
LOG_FORMAT: Final[str] = (
    "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
)
DATE_FORMAT: Final[str] = "%Y-%m-%d %H:%M:%S"


# Database
DATABASE_NAME: Final[str] = "jarvis001.db"
DATABASE_TIMEOUT: Final[int] = 30


# Artificial Intelligence
DEFAULT_AI_PROVIDER: Final[str] = "local"
DEFAULT_MODEL: Final[str] = "default"
MAX_CONTEXT_LENGTH: Final[int] = 8192


# Memory
MEMORY_ENABLED: Final[bool] = True
MAX_MEMORY_ITEMS: Final[int] = 1000


# Speech
VOICE_ENABLED: Final[bool] = True
MICROPHONE_ENABLED: Final[bool] = False
WAKE_WORD_ENABLED: Final[bool] = False


# Automation
AUTOMATION_ENABLED: Final[bool] = True
ALLOW_SYSTEM_COMMANDS: Final[bool] = False


# Security
ENABLE_CONFIRMATION_FOR_DANGEROUS_ACTIONS: Final[bool] = True
ENABLE_AUDIT_LOGGING: Final[bool] = True


# Performance
DEFAULT_WORKER_THREADS: Final[int] = 4
CACHE_ENABLED: Final[bool] = True
CACHE_MAX_ITEMS: Final[int] = 128


# File Extensions
CONFIG_FILE_EXTENSION: Final[str] = ".json"
DATABASE_FILE_EXTENSION: Final[str] = ".db"
PLUGIN_FILE_EXTENSION: Final[str] = ".py"
LOG_FILE_EXTENSION: Final[str] = ".log"