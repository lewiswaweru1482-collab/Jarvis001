"""
Environment configuration for Jarvis001.

This module reads environment variables from the operating system.
These values may override the application's default configuration
when available.
"""

import os

from typing import Final


# Application
APPLICATION_ENV: Final[str] = os.getenv("APPLICATION_ENV", "development")
DEBUG: Final[bool] = os.getenv("DEBUG", "True").lower() == "true"


# Operating System
USERNAME: Final[str] = os.getenv("USERNAME", "Unknown")
COMPUTER_NAME: Final[str] = os.getenv("COMPUTERNAME", "Unknown")
OPERATING_SYSTEM: Final[str] = os.getenv("OS", "Unknown")


# Artificial Intelligence
OPENAI_API_KEY: Final[str | None] = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY: Final[str | None] = os.getenv("ANTHROPIC_API_KEY")
GEMINI_API_KEY: Final[str | None] = os.getenv("GEMINI_API_KEY")