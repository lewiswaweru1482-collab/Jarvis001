"""
Application settings for Jarvis001.

This module creates the central Settings object used throughout the
application. It combines configuration values from the defaults,
environment, and paths modules into a single interface.
"""

from config import defaults
from config import environment
from config import paths


class Settings:
    """Central application configuration."""

    def __init__(self) -> None:
        # Application
        self.app_id = defaults.APP_ID
        self.app_name = defaults.APP_NAME
        self.version = defaults.VERSION
        self.author = defaults.AUTHOR
        self.company = defaults.COMPANY

        # Window
        self.window_title = defaults.WINDOW_TITLE
        self.window_width = defaults.WINDOW_WIDTH
        self.window_height = defaults.WINDOW_HEIGHT
        self.window_min_width = defaults.WINDOW_MIN_WIDTH
        self.window_min_height = defaults.WINDOW_MIN_HEIGHT

        # User Interface
        self.default_theme = defaults.DEFAULT_THEME
        self.default_font = defaults.DEFAULT_FONT
        self.default_font_size = defaults.DEFAULT_FONT_SIZE

        # Localization
        self.default_language = defaults.DEFAULT_LANGUAGE
        self.default_locale = defaults.DEFAULT_LOCALE
        self.default_timezone = defaults.DEFAULT_TIMEZONE
        self.default_date_format = defaults.DEFAULT_DATE_FORMAT
        self.default_time_format = defaults.DEFAULT_TIME_FORMAT
        self.default_encoding = defaults.DEFAULT_ENCODING

        # Logging
        self.log_level = defaults.LOG_LEVEL
        self.log_file_name = defaults.LOG_FILE_NAME
        self.log_format = defaults.LOG_FORMAT
        self.date_format = defaults.DATE_FORMAT

        # Database
        self.database_name = defaults.DATABASE_NAME
        self.database_timeout = defaults.DATABASE_TIMEOUT

        # Artificial Intelligence
        self.default_ai_provider = defaults.DEFAULT_AI_PROVIDER
        self.default_model = defaults.DEFAULT_MODEL
        self.max_context_length = defaults.MAX_CONTEXT_LENGTH

        # Memory
        self.memory_enabled = defaults.MEMORY_ENABLED
        self.max_memory_items = defaults.MAX_MEMORY_ITEMS

        # Speech
        self.voice_enabled = defaults.VOICE_ENABLED
        self.microphone_enabled = defaults.MICROPHONE_ENABLED
        self.wake_word_enabled = defaults.WAKE_WORD_ENABLED

        # Automation
        self.automation_enabled = defaults.AUTOMATION_ENABLED
        self.allow_system_commands = defaults.ALLOW_SYSTEM_COMMANDS

        # Security
        self.enable_confirmation_for_dangerous_actions = (
            defaults.ENABLE_CONFIRMATION_FOR_DANGEROUS_ACTIONS
        )
        self.enable_audit_logging = defaults.ENABLE_AUDIT_LOGGING

        # Performance
        self.default_worker_threads = defaults.DEFAULT_WORKER_THREADS
        self.cache_enabled = defaults.CACHE_ENABLED
        self.cache_max_items = defaults.CACHE_MAX_ITEMS

        # File Extensions
        self.config_file_extension = defaults.CONFIG_FILE_EXTENSION
        self.database_file_extension = defaults.DATABASE_FILE_EXTENSION
        self.plugin_file_extension = defaults.PLUGIN_FILE_EXTENSION
        self.log_file_extension = defaults.LOG_FILE_EXTENSION

        # Environment
        self.application_env = environment.APPLICATION_ENV
        self.debug = environment.DEBUG
        self.username = environment.USERNAME
        self.computer_name = environment.COMPUTER_NAME
        self.operating_system = environment.OPERATING_SYSTEM

        self.openai_api_key = environment.OPENAI_API_KEY
        self.anthropic_api_key = environment.ANTHROPIC_API_KEY
        self.gemini_api_key = environment.GEMINI_API_KEY

        # Project Paths
        self.project_root = paths.PROJECT_ROOT
        self.src_dir = paths.SRC_DIR

        self.assets_dir = paths.ASSETS_DIR
        self.icons_dir = paths.ICONS_DIR
        self.images_dir = paths.IMAGES_DIR
        self.sounds_dir = paths.SOUNDS_DIR
        self.themes_dir = paths.THEMES_DIR

        self.data_dir = paths.DATA_DIR
        self.database_dir = paths.DATABASE_DIR
        self.cache_dir = paths.CACHE_DIR
        self.backups_dir = paths.BACKUPS_DIR
        self.memory_dir = paths.MEMORY_DIR
        self.models_dir = paths.MODELS_DIR

        self.docs_dir = paths.DOCS_DIR
        self.logs_dir = paths.LOGS_DIR
        self.plugins_dir = paths.PLUGINS_DIR
        self.temp_dir = paths.TEMP_DIR
        self.tests_dir = paths.TESTS_DIR

        self.database_file = paths.DATABASE_FILE
        self.log_file = paths.LOG_FILE


settings = Settings()