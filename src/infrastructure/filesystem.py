"""
This module provides centralized functions for file and directory operations used
used throughout the application.
"""
from pathlib import Path
import shutil
from typing import Union

#type alias
pathType= Union[Path, str]

def ensure_directory(path: pathType) -> Path:
    """"
    create directory if it does not exist, and return the Path object.
    """
    directory = Path(path)
    directory.mkdir( 
        parents=True,
          exist_ok=True
          )
    return directory

def file_exists(path: pathType) -> bool:
    """
    Check if a file exists at the given path.
    """
    return Path(path).is_file()
def directory_exists(path: pathType) -> bool:
    """
    Check if a directory exists at the given path.
    """
    return Path(path).is_dir()

def read_text(path: pathType) -> str:
    """
    Reads and returns text from a file.
    """
    file_path = Path(path)
    return file_path.read_text(
          encoding='utf-8'
    )
def  write_text(
        path:pathType,
        content:str,
) -> None:
    """
    Writes text content to a file.
    """
    file_path = Path(path)
    file_path.write_text(
        content,
        encoding='utf-8'
    )

def copy_file(
        src: pathType,
        destination: pathType,
) -> None:
    """
    copies a file to a new location
    """
    shutil.copy2(src, destination)

def move_file (
        source: pathType,
        destination: pathType,
) -> None:
    """
    Moves a file to a new location.
    """
    shutil.move(source, destination)

def delete_file(path:pathType) ->None:
    """
    Delete a file"""

    file_path =Path(path)

    if file_path.exists():
        file_path.unlink()

def list_files(path:pathType) -> list[Path]:
    """Returns all files inside a directory.
    """
    directory =Path(path)
    return[
        item
        for item in directory.iterdir()
        if item.is_file()   
    ]


