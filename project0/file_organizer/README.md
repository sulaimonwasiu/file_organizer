# File Organizer (project0)

A small automation tool that watches a folder and automatically organizes incoming files by type. It uses watchdog for filesystem events and custom rules to categorize and move files.

## 🚀 Features

- Folder watcher for new and moved files
- File readiness check before processing
- Automatic categorization via organizer module
- Resilient retry path for partially-written files
- Logging and error handling

## 📁 Project structure

- `main.py`: entry point for running the watcher
- `watcher.py`: filesystem event handler and monitor loop
- `organizer.py`: file categorization/move logic
- `utils.py`: helper utilities (e.g., `is_file_ready`)
- `config.py`: configurable constants and defaults
- `logger.py`: logging setup

## ⚙️ Requirements

- Python 3.10+
- Dependencies in `requirements.txt` (or install directly below)

## 🛠️ Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If `requirements.txt` is not present:

```bash
pip install watchdog
```

## ▶️ Usage

Run from repository root:

```bash
python main.py --path "/Users/myuser/Downloads" --recursive --log-level INFO
```

If you do not pass `--path`, it defaults to `config.WATCH_FOLDER` (usually `~/Downloads`).

### Options

- `--path`: folder to watch and organize (default from `config.py`)
- `--recursive`: watch subfolders recursively
- `--dry-run`: show actions without moving files
- `--log-level`: `DEBUG`, `INFO`, `WARNING`, `ERROR` (default `INFO`)

### Example

1. real operation:

    ```bash
    python main.py --path ~/Downloads --recursive
    ```

2. check changes without touching files:

    ```bash
    python main.py --path ~/Downloads --dry-run --log-level DEBUG
    ```

## 🧩 How it works

### 1) Watcher

`watcher.py` registers a handler on a directory with `watchdog.observers.Observer`.

- `FileHandler.on_created`: handles new files
- `FileHandler.on_moved`: handles files moved into watched folder
- `FileHandler.on_modified`: retry attempt on file updates

### 2) Readiness check

`organize_file_path(path)` calls `is_file_ready(path)` from `utils.py` to avoid processing incomplete files.
It retries up to 4 times with a short delay.

### 3) Organizer

`organizer.organize_file(path)` contains logic to determine destination category and move the file.
This module is intentionally pluggable; add rules in `organizer.py`.

## 🧪 Testing

Use pytest and temporary filesystem fixtures:

```bash
pip install pytest
pytest
```

### Suggested test coverage

- `is_file_ready()` returns False for locked/incomplete files
- `organize_file_path()` retries until ready and logs warnings
- `FileHandler` triggers dest path on creation/move

## 🧾 Logging

`logger.py` should be configured with a rotating file or console stream. Example:

```python
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
```

## 📦 Packaging

To package as a module:

1. Add `pyproject.toml`/`setup.cfg`
2. Declare entry point `file_organizer=main:main`
3. Publish or install as editable mode

## 💡 Notes

- Works best on local file systems (watchdog may behave differently on remote/NFS)
- For production, add lock-file support and backlog persistence

## 🏗️ Improvements to consider

- Rule-based classification from a config file
- Duplicate detection and no-op handling
- Optional recursive directory watching
- CLI with `click` and meaningful return codes

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Add tests
4. Open PR with description

## 📜 License

MIT
