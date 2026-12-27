import logging
from datetime import datetime
from config.paths import LOGS_DIR
from config.settings import settings

LOGGER_NAME = "Jarvis001"
def create_log_file() -> str:
    """
        create the daily log fie path.
          """
    current_date = datetime.now().strftime("%Y-%m-%d")
    return str(
        LOGS_DIR / f"jarvis001_{current_date}.log"
        
    )

def  create_logger() -> logging.logger:
        """
        create and configure the jarvis001 logger.
        """
        logger = logging.getLogger(LOGGER_NAME)

        #prevent duplicate handlers
        if logger.handlers:
            return logger
        
        logger.setLevel(settings.LOG_LEVEL)
        formatter = logging.Formatter(
             settings.log_format,
             settings.date_format
        )


        #console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        #console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        #file handler
        file_handler = logging.FileHandler(
             create_log_file(),
             encoding="utf-8"
             )
        file_handler.setFormatter(formatter)


        #register handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler) 
        return logger

#shared logger instance
logger = create_logger()    
        