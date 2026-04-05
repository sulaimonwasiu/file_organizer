# 📂 Intelligent File Organizer (CLI + AI Powered)

An event-driven Python automation tool that **automatically organizes files in your Downloads folder** using:

* 📁 Rule-based categorization (by file type)
* 🧠 AI-powered classification (offline, no API required)
* 🔁 Real-time file monitoring
* 🧹 Duplicate detection (hash-based)
* 🏷️ Smart renaming (collision-safe)
* 💻 Full CLI interface (`organizer` command)

---

# 🚀 Overview

This project is a **production-style automation + CLI tool** designed to eliminate clutter in your Downloads folder.

It:

1. Scans existing files
2. Watches for new files in real-time
3. Classifies and organizes them intelligently

---

# 🧱 Folder Structure After Organization

```
Downloads/
├── Documents/
├── Images/
├── Videos/
├── Archives/
└── Research/
    ├── MachineLearning/
    ├── PowerSystems/
    ├── Finance/
    └── ControlSystems/
```

---

# ✨ Features

## ✅ CLI-Based Tool

Run everything via:

```
organizer watch
organizer run
organizer classify file.pdf
```

---

## 🔁 Real-Time File Monitoring

* Uses `watchdog`
* Detects file creation and movement instantly
* No polling or manual refresh

---

## 🧠 AI-Based Classification (Offline)

* Uses `sentence-transformers`
* Model: `all-MiniLM-L6-v2`
* No API or subscription required

### Classification Categories:

* Machine Learning
* Power Systems
* Finance
* Control Systems

---

## 📁 Rule-Based Fallback

If AI fails or text is insufficient:

* `.pdf`, `.docx`, `.txt` → Documents
* `.jpg`, `.png` → Images
* `.mp4`, `.mkv` → Videos
* `.zip`, `.rar` → Archives

---

## 🧹 Duplicate Detection

* Uses file hashing (MD5)
* Automatically removes duplicate files

---

## 🏷️ Smart Renaming

* Prevents overwriting
* Adds timestamps to resolve conflicts

---

## ⚡ Startup + Real-Time Processing

* Organizes existing files on startup (`organizer run`)
* Continues monitoring (`organizer watch`)

---

## 🛡️ Safe Processing

* Ignores already organized folders
* Skips incomplete downloads
* Prevents infinite re-processing loops

---

# 🧠 System Architecture

```
           INPUT (Downloads)
                  │
                  ▼
        File Watcher (watchdog)
                  │
                  ▼
        Validation Layer
    (ready check, ignore rules)
                  │
                  ▼
        Classification Layer
   (AI + keyword + filename signals)
                  │
                  ▼
        Deduplication + Renaming
                  │
                  ▼
        Organized Storage
```

---

# 📦 Installation

## 1. Clone Repository

```
git clone https://github.com/your-username/file-organizer.git
cd file-organizer
```

---

## 2. Create Virtual Environment

```
python -m venv venv
source venv/bin/activate  # Mac/Linux
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

OR manually:

```
pip install typer watchdog sentence-transformers PyPDF2
```

---

## 4. Install CLI Tool (IMPORTANT)

```
pip install -e .
```

👉 This enables the `organizer` command globally.

---

# ▶️ Usage

## 🔹 Organize Once

```
organizer run
```

👉 Scans and organizes existing files

---

## 🔹 Start Real-Time Watcher

```
organizer watch
```

👉 Keeps running and organizes new files automatically

---

## 🔹 Classify a Single File

```
organizer classify file.pdf
```

---

## 🔹 Help Menu

```
organizer --help
```

---

# ⚙️ Configuration

Edit `file_organizer/config.py`:

```
WATCH_FOLDER = Path.home() / "Downloads"

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Archives": [".zip", ".rar"],
}
```

---

# 🧠 AI Classification Details

## Workflow

1. Extract text (first few pages of PDF)
2. Generate embeddings
3. Compare with category descriptions
4. Apply confidence threshold
5. Assign best category

---

## ⚠️ Known Limitations

* PDF text extraction may fail for scanned documents
* Embedding model is lightweight (not highly specialized)
* Classification accuracy depends on text quality

---

## 🔧 Improvements Implemented

* Rich category descriptions
* Confidence threshold
* Hybrid rule + AI classification
* Filename-based signal boosting

---

# ⚠️ Notes

## Hugging Face Warning

```
Warning: You are sending unauthenticated requests to the HF Hub
```

✔ Safe to ignore
✔ Model is cached locally after first download

---

# 🧪 Testing Scenarios

* Same filename → renamed correctly
* Duplicate file → removed
* AI papers → classified under MachineLearning
* Large downloads → processed after completion
* Files inside subfolders → ignored

---

# 🛠️ Project Structure

```
file_organizer/
├── __init__.py
├── cli.py          # CLI entry point
├── config.py
├── organizer.py
├── watcher.py
├── classifier.py
├── utils.py
└── logger.py

setup.py            # CLI configuration
```

---

# 🔥 CLI Architecture

```
User Command
   │
   ▼
Typer CLI (cli.py)
   │
   ▼
Core Modules
(organizer, watcher, classifier)
```

---

# 🚨 Troubleshooting

## ❌ ModuleNotFoundError: file_organizer

Fix:

```
pip uninstall file-organizer -y
pip install -e .
```

Ensure:

* `__init__.py` exists
* You are in project root

---

## ❌ CLI Command Not Found

Fix:

```
pip install -e .
```

---

# 🔮 Future Improvements

* 📊 SQLite metadata storage
* 🔍 File search interface
* 🧠 Fine-tuned classifier
* ⚡ Hash caching
* 🖥️ Background daemon (auto-start)
* 📦 PyPI deployment (`pip install organizer`)

---

# 💡 Use Cases

* Researchers organizing papers
* Developers managing downloads
* Students managing course materials
* General file cleanup automation

---

# 🧑‍💻 Author

Built as part of a journey into:

* Automation Engineering
* Backend Systems
* AI-powered workflows

---

# 📜 License

MIT License
