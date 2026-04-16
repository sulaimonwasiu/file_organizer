import time
import logging
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Local imports
from file_organizer.organizer import organize_file
from file_organizer.utils import is_file_ready, is_already_organized
from file_organizer.config import WATCH_FOLDER, FILE_CATEGORIES


def get_category_folders():
    """
    Dynamically derive category folders from config.
    """
    return set(FILE_CATEGORIES.keys()) | {"Others", "Research"}



class FileHandler(FileSystemEventHandler):

    def on_created(self, event):
        """Catches new files (downloads, copies, new saves)."""
        if not event.is_directory:
            logging.info(f"File created/copied: {event.src_path}")
            self.handle_processing(event.src_path)

    def on_moved(self, event):
        """Catches files moved into the folder."""
        if not event.is_directory:
            logging.info(f"File moved in: {event.dest_path}")
            self.handle_processing(event.dest_path)

    def handle_processing(self, path):
        file_path = Path(path)

        try:
            # 🚫 Skip files already inside category folders
            if is_already_organized(file_path):
                logging.info(f"Skipping already organized file: {file_path}")
                return

            # 🚫 Skip temporary/system files (optional but useful)
            if file_path.name.startswith("."):
                return

            # ✅ Process only when file is stable
            if is_file_ready(path):
                organize_file(file_path)
            else:
                logging.warning(f"File still being written: {file_path}")

        except Exception as e:
            logging.error(f"Error processing {file_path}: {e}")


def start_watching(folder=WATCH_FOLDER):
    event_handler = FileHandler()
    observer = Observer()

    # Only watch top-level directory (important!)
    observer.schedule(event_handler, str(folder), recursive=False)

    observer.start()
    logging.info(f"Watching folder: {folder}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()