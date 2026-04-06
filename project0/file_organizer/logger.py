import logging
from pathlib import Path

def setup_logger():
    log_file = Path(__file__).parent.parent / "organizer.log"
    
    # Ensure parent directory exists
    log_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Clear any existing handlers to avoid duplicates
    root_logger = logging.getLogger()
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)
    
    # Create file handler
    file_handler = logging.FileHandler(log_file, mode='a')
    file_handler.setLevel(logging.INFO)
    
    # Create console handler for debugging
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Configure root logger
    root_logger.setLevel(logging.WARNING)  # Default to WARNING for all libraries
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    
    # Set file_organizer to INFO level to capture project logs
    file_organizer_logger = logging.getLogger('file_organizer')
    file_organizer_logger.setLevel(logging.INFO)
    
    # Suppress verbose logs from other libraries
    logging.getLogger('watchdog').setLevel(logging.WARNING)
    logging.getLogger('typer').setLevel(logging.WARNING)
    logging.getLogger('sentence_transformers').setLevel(logging.WARNING)
    
    logging.info(f"Logger initialized. Logging to: {log_file}")