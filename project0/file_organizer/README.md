# 📂 Intelligent File Organizer

An event-driven Python automation system that **automatically organizes files in your Downloads folder** using:

*   📁 Rule-based categorization (by file type)
* 🧠 AI-powered classification (offline, no API)
* 🔁 Real-time file monitoring
* 🧹 Duplicate detection (hash-based)
* 🏷️ Smart renaming (collision-safe)

---

## 🚀 Overview

This project is a **production-style automation tool** that eliminates manual file organization.

It watches your Downloads folder and intelligently moves files into structured directories such as:

```
Downloads/
├── Documents/
├── Images/
├── Videos/
├── Archives/
└── Research/
    ├── PowerSystems/
    ├── MachineLearning/
    ├── Finance/
    └── ControlSystems/
```

---

## ✨ Features

### ✅ Real-Time File Monitoring

* Uses watchdog to detect file creation and movement
* Processes files instantly (no polling loops)

### 🧠 AI-Based Classification (Offline)

* Uses local embeddings (no API required)
* Classifies documents into:

  * Power Systems
  * Machine Learning
  * Finance
  * Control Systems

### 📁 Rule-Based Fallback

* Files without meaningful text are categorized by extension:

  * `.pdf`, `.docx` → Documents
  * `.jpg`, `.png` → Images
  * etc.

### 🔁 Duplicate Detection

* Uses file hashing (MD5)
* Automatically deletes duplicate files

### 🏷️ Smart Renaming

* Prevents overwriting files
* Adds timestamps and resolves naming conflicts

### ⚡ Startup + Real-Time Processing

* Organizes existing files on startup
* Continues monitoring for new files

### 🛡️ Safe Processing

* Skips files already organized
* Avoids processing incomplete downloads

---

## 🧠 System Architecture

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
        AI Classification Layer
      (text extraction + embeddings)
                  │
                  ▼
        Deduplication + Renaming
                  │
                  ▼
        Organized Storage
```

---

## 📦 Installation

### 1. Clone the Repository

```
git clone https://github.com/your-username/file-organizer.git
cd file-organizer
```

---

### 2. Create Virtual Environment (Recommended)

```
python -m venv venv
source venv/bin/activate  # Mac/Linux
```

---

### 3. Install Dependencies

```
pip install watchdog sentence-transformers PyPDF2
```

---

## ▶️ Usage

### Run the Application

```
python main.py
```

### What Happens:

1. Initial scan organizes existing files in Downloads
2. Watcher starts monitoring for new files
3. Files are automatically:

   * Classified
   * Renamed
   * Moved

---

## ⚙️ Configuration

Edit `config.py` to customize behavior:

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

## 🧠 AI Classification Details

* Model: `all-MiniLM-L6-v2`
* Runs locally (offline)
* Uses semantic similarity to classify text

### Workflow:

1. Extract text from file (PDF/TXT)
2. Generate embedding
3. Compare with predefined category embeddings
4. Assign best match

---

## ⚠️ Notes

### Hugging Face Warning

You may see:

```
Warning: You are sending unauthenticated requests to the HF Hub
```

This is not an error. It simply means:

* Model is being downloaded without authentication
* Can be ignored for local use

---

### Performance Considerations

* Duplicate detection is currently O(n) per folder
* Can be optimized using a hash cache (future improvement)

---

## 🧪 Testing Scenarios

* Add files with same name → should rename safely
* Add duplicate files → should delete duplicate
* Add PDFs with different topics → should classify correctly
* Add large files → should wait until fully downloaded

---

## 🛠️ Project Structure

```
file_organizer/
├── main.py          # Entry point
├── config.py        # Configuration
├── organizer.py     # Core logic
├── watcher.py       # File system watcher
├── utils.py         # Helper functions
├── classifier.py    # AI classification
└── logger.py        # Logging setup
```

---

## 🔮 Future Improvements

* 📊 Metadata storage (SQLite)
* 🔍 Search interface for organized files
* 🧠 Advanced NLP (summarization, tagging)
* ⚡ Hash caching for faster duplicate detection
* 🖥️ CLI tool (`organizer --watch`)
* 🔄 Background service (auto-start on boot)

---

## 💡 Use Cases

* Researchers organizing papers
* Developers managing downloads
* Students handling study materials
* Anyone with a cluttered Downloads folder 😄

---

## 🧑‍💻 Author

Built as part of a journey into:

* Automation Engineering
* AI-powered systems
* Intelligent workflows

---

## 📜 License

MIT License
