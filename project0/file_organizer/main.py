from file_organizer.logger import setup_logger
from file_organizer.config import WATCH_FOLDER
from file_organizer.watcher import start_watching
from file_organizer.organizer import organize_all


def main():
    setup_logger()

    print("Running initial scan...")
    organize_all()   # ✅ Handle existing files

    print("Starting real-time watcher...")
    start_watching(WATCH_FOLDER)


if __name__ == "__main__":
    main()

