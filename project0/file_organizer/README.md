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

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd file-organizer
```

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🧱 Database Initialization

The system uses SQLite.

Initialize the database:

```python
from file_organizer.database import init_db
init_db()
```

Or automatically via CLI (recommended).

---

## ▶️ Usage

### Run Organizer Once

```bash
organizer run
```

---

### Start Watch Mode

```bash
organizer watch
```

---

### Classify a File

```bash
organizer classify path/to/file.pdf
```

---

### Search Files

```bash
organizer search "Research/MachineLearning"
```

---

### View Stats

```bash
organizer stats
```

---

## ⚠️ Important Notes

### 📌 Category Format

Categories are stored as:

```
Research/MachineLearning
```

So searching must match this format unless normalization is added.

---

### 📌 File Readiness

The system ensures files are fully written before processing to avoid:

* Partial reads
* Corrupted classification
* Failed hashing

---

### 📌 Idempotent Processing

Files are processed safely:

* No repeated timestamp stacking
* No uncontrolled duplication
* Consistent results across runs

---

## 🧠 Design Philosophy

This project is built around:

### ✅ State Consistency

Database and filesystem are kept in sync.

### ✅ Idempotency

Running the organizer multiple times produces stable results.

### ✅ Extensibility

The system is designed to evolve into:

* Web dashboard
* Research assistant platform
* File intelligence system

---

## 🔮 Future Improvements

* 🌐 Web UI (FastAPI + frontend dashboard)
* 🧹 Repair command (sync DB ↔ filesystem)
* 🔁 Duplicate management tools
* 📈 Analytics dashboard
* 🤖 Improved AI classification (LLMs / embeddings)
* ☁️ Cloud sync support

---

## 🐞 Troubleshooting

### Files not being processed?

* Ensure watcher is running
* Check logs
* Verify `is_file_ready` logic

---

### Search returns nothing?

* Confirm category format matches DB
* Check if files were inserted correctly

---

### Duplicate handling unexpected?

* Verify file hash computation
* Ensure database is initialized

---

## 🤝 Contributing

Contributions are welcome!

* Fork the repo
* Create a feature branch
* Submit a pull request

---

## 📄 License

MIT License

---

## 👨‍💻 Author

Built as part of a larger vision toward:

> **AI-powered research and file intelligence systems**
