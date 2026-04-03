from logger import setup_logger
from config import WATCH_FOLDER
from watcher import start_watching
from organizer import organize_all


def main():
    setup_logger()

    print("Running initial scan...")
    organize_all()   # ✅ Handle existing files

    print("Starting real-time watcher...")
    start_watching(WATCH_FOLDER)


if __name__ == "__main__":
    main()
