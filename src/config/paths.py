"""
Centralized project paths for Jarvis001.

This module defines the locations of the project's directories and files.
All modules should import paths from here instead of hard-coding file or
folder locations.
"""

from pathlib import Path


# Project
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
SRC_DIR = PROJECT_ROOT / "src"


# Assets
ASSETS_DIR = PROJECT_ROOT / "assets"
ICONS_DIR = ASSETS_DIR / "icons"
IMAGES_DIR = ASSETS_DIR / "images"
SOUNDS_DIR = ASSETS_DIR / "sounds"
THEMES_DIR = ASSETS_DIR / "themes"


# Data
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_DIR = DATA_DIR / "database"
CACHE_DIR = DATA_DIR / "cache"
BACKUPS_DIR = DATA_DIR / "backups"
MEMORY_DIR = DATA_DIR / "memory"
MODELS_DIR = DATA_DIR / "models"


# Documentation
DOCS_DIR = PROJECT_ROOT / "docs"


# Logs
LOGS_DIR = PROJECT_ROOT / "logs"


# Plugins
PLUGINS_DIR = PROJECT_ROOT / "plugins"


# Temporary Files
TEMP_DIR = PROJECT_ROOT / "temp"


# Tests
TESTS_DIR = PROJECT_ROOT / "tests"


# Database Files
DATABASE_FILE = DATABASE_DIR / "jarvis001.db"


# Log Files
LOG_FILE = LOGS_DIR / "jarvis001.log"