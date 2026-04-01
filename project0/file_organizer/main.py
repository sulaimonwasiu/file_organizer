from organizer import organize_all
from logger import setup_logger

def main():
    setup_logger()
    organize_all()
    print("Files organized successfully!")

if __name__ == "__main__":
    main()