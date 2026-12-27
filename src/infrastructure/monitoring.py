"""
This module provides system and process monitoring information
using the psutil library
"""

from datetime import datetime
from pathlib import Path
import platform
import time
import sys
import os

import psutil

  #Application start time
START_TIME = time.time()

def get_cpu_usage() -> dict:
  """
  Returns cpu usage information.
  """
  return {
    "usage": psutil.cpu_percent(interval=1)
  }

def get_memory_usage() ->dict:
  """
  Returns memory usage information.
  """

  memory = psutil.virtual_memory()
  return {
    "total": memory.total,
    "available": memory.available,
    "used": memory.used,
    "free": memory.free,
    "percent": memory.percent
  }

def get_disk_usage(path: str | Path | None = None) -> dict:
  """
  Returns disk usage information.
  """
  if path is None:
    path = os.environ.get("system_drive", "C:\\")

  disk = psutil.disk_usage(path)
  return {
    "total": disk.total,
    "available": disk.available,
    "used": disk.used,
    "free": disk.free,
    "percent": disk.percent
  }

def get_battery_info() -> dict:
  """
  Returns battery information.
  """
  battery = psutil.sensors_battery()
  if battery is None:
    return {
      "available": False
    }

  return {
    "available": True,
    "percent": battery.percent,
    "plugged_in": battery.power_plugged,
    "charging": battery.charging,
    "time_left": battery.secsleft 
  }

def get_platform_info() -> dict:
  """ 
  Returns platform information.
 """
  return {
    "system": platform.system(),
    "node": platform.node(),
    "release": platform.release(),
    "version": platform.version(),
    "machine": platform.machine(),
    "processor": platform.processor()
  }

def get_python_info() -> dict:
  """
  Returns python information.
  """
  return {
    "version": sys.version,
    "implementation": platform.python_implementation(),
    "compiler": platform.python_compiler()
  }
def get_uptime() -> dict:
  """
  Returns uptime information.
  """
  uptime_seconds = time.time() - START_TIME
  uptime_string = str(datetime.timedelta(seconds=uptime_seconds))
  return {
    "uptime_seconds": uptime_seconds,
    "uptime_string": uptime_string
  }

def get_process_info() -> dict:
  """
  Returns process information.
  """
  process = psutil.Process()
  return {
    "pid": process.pid,
    "name": process.name(),
    "status": process.status(),
    "create_time": process.create_time(),
    "cpu_percent": process.cpu_percent(interval=1),
    "memory_percent": process.memory_percent(),
    "num_threads": process.num_threads()
  }

def get_system_info() -> dict:
  """
  Returns system information.
  """
  return {
    "cpu": get_cpu_usage(),
    "memory": get_memory_usage(),
    "disk": get_disk_usage(),
    "battery": get_battery_info(),
    "platform": get_platform_info(),
    "python": get_python_info(),
    "uptime": get_uptime(),
    "process": get_process_info(),
    "timestamp": datetime.now().isoformat()
  }

