"""
database backup utilities for jarvis001
"""
from datetime import datetime
import shutil
from config.paths import DATABASE_DIR

DATABASE_FILE = DATABASE_DIR /   "jarvis001.db"
BACKUP_DIR = DATABASE_DIR /"backup"

class BackupManager:
    """
    Handles database backup operations.
    """

    def _init_(self):
        BACKUP_DIR.mkdir(
            parents =True,
            exist_ok = True 
        )

    def create_backup(self):
        """
        create a timestamped database backup.
        """
        timestamp =datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )
        backup_file =(
            BACKUP_DIR /
            f"backup_{timestamp}.db"
        )

        (
            shutil.copy2(
                DATABASE_FILE,
                backup_file
            )
        )
        return backup_file
    
    def restore_backup(
            self,
            backup_file
            ):
        """
        Restore the database from a backup.
        """

        shutil.copy2(
            backup_file,
            DATABASE_FILE
        )
    def list_backups(self):
        """
        Returns all available backups.
        """

        return sorted(
            BACKUP_DIR.glob("*.db"),
            reverse = True
        )

    