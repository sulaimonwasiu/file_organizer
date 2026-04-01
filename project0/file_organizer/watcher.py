# watcher.py

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from organizer import organize_file
from utils import is_file_ready
import time
import logging
import time
import os


class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            logging.info(f"New file detected: {event.src_path}")
            organize_file_path(event.src_path)


def organize_file_path(path):
    from pathlib import Path
    file_path = Path(path)

    try:
        if is_file_ready(path):
            organize_file(file_path)
        else:
            logging.warning(f"File not ready: {file_path}")
    except Exception as e:
        logging.error(f"Error handling {file_path}: {e}")


def start_watching(folder):
    event_handler = FileHandler()
    observer = Observer()
    observer.schedule(event_handler, str(folder), recursive=False)

    observer.start()
    logging.info(f"Watching folder: {folder}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    
    observer.join()