# 📂 Intelligent File Organizer

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![SQLite](https://img.shields.io/badge/Database-SQLite-blue.svg)](https://www.sqlite.org/)

> An intelligent, AI-powered file organization system with real-time monitoring, web dashboard, and comprehensive analytics.

## ✨ Overview

**Intelligent File Organizer** is a production-ready automation tool that transforms chaotic download folders into well-organized, searchable archives. Built with modern Python technologies, it combines AI-powered classification, real-time file monitoring, and a beautiful web dashboard to provide complete file management intelligence.

### 🎯 Key Features

- 🤖 **AI-Powered Classification**: Uses sentence transformers for intelligent file categorization
- 📊 **Real-Time Web Dashboard**: Beautiful analytics interface with interactive charts
- 🔄 **Event-Driven Processing**: Monitors file system changes automatically
- 🧹 **Duplicate Detection**: Hash-based duplicate removal
- 🏷️ **Smart Renaming**: Collision-safe file organization
- 📱 **RESTful API**: Full programmatic access
- 💻 **CLI Interface**: Command-line operations for automation
- 📈 **Analytics**: Comprehensive file organization statistics

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   File System   │───▶│  File Watcher   │───▶│ Classification  │
│   (Downloads)   │    │   (Watchdog)    │    │   Engine (AI)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Validation    │───▶│ Deduplication  │───▶│   Database      │
│   & Safety      │    │   & Renaming    │    │   (SQLite)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   REST API      │───▶│   Web Dashboard │───▶│   Analytics     │
│   (FastAPI)     │    │   (HTML/CSS/JS) │    │   (Charts.js)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip package manager
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/file-organizer.git
   cd file-organizer
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   # venv\Scripts\activate   # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # OR for development
   pip install -e .
   ```

4. **Initialize database**
   The database is automatically initialized when you run any CLI command. No manual setup required.

### Basic Usage

**Organize existing files:**
```bash
organizer run
```

**Start real-time monitoring:**
```bash
organizer watch
```

**View web dashboard:**
```bash
# Start the web server
python -m uvicorn file_organizer.api.main:app --host 127.0.0.1 --port 8001 --reload

# Open in browser: http://127.0.0.1:8001/dashboard
```

## 📋 Detailed Features

### 🤖 AI Classification Engine

- **Model**: `all-MiniLM-L6-v2` (sentence-transformers)
- **Offline Processing**: No API keys or internet required
- **Categories**: Machine Learning, Power Systems, Finance, Control Systems
- **Fallback**: Rule-based classification for non-text files

### 📊 Web Dashboard

- **Real-time Analytics**: Live file organization statistics
- **Interactive Charts**: Category distribution, activity timelines
- **File Type Analysis**: Comprehensive file format breakdown
- **Recent Activity**: Live feed of organized files
- **Responsive Design**: Mobile-friendly interface

### 🔄 File Processing Pipeline

1. **File Detection**: Real-time monitoring with watchdog
2. **Readiness Check**: Ensures files are fully written
3. **Validation**: Skips system files and temporary downloads
4. **Classification**: AI + rule-based categorization
5. **Deduplication**: MD5 hash comparison
6. **Renaming**: Timestamp-based conflict resolution
7. **Organization**: Structured folder hierarchy

### 🗂️ Organization Structure

```
Downloads/
├── Documents/
│   ├── PDFs/
│   ├── Word Documents/
│   └── Text Files/
├── Images/
│   ├── Photos/
│   └── Screenshots/
├── Videos/
├── Archives/
├── Audio/
└── Research/
    ├── MachineLearning/
    ├── PowerSystems/
    ├── Finance/
    └── ControlSystems/
```

## 🛠️ CLI Commands

| Command | Description | Example |
|---------|-------------|---------|
| `organizer run` | Process existing files | `organizer run` |
| `organizer watch` | Start real-time monitoring | `organizer watch` |
| `organizer classify <file>` | Classify specific file | `organizer classify document.pdf` |
| `organizer search <query>` | Search organized files | `organizer search "MachineLearning"` |
| `organizer stats` | Show statistics | `organizer stats` |
| `organizer list` | List all files | `organizer list` |

## 🌐 API Reference

### Endpoints

#### Analytics
- `GET /api/analytics/overview` - System overview statistics
- `GET /api/analytics/categories` - Category distribution data
- `GET /api/analytics/activity` - Recent activity timeline
- `GET /api/analytics/file-types` - File type breakdown

#### Files
- `GET /api/files/recent` - Recently organized files
- `GET /api/files/search?q=<query>` - Search files by category
- `GET /api/files/stats` - File statistics

#### Dashboard
- `GET /dashboard` - Web dashboard interface

### Example API Usage

```python
import requests

# Get overview statistics
response = requests.get("http://127.0.0.1:8001/api/analytics/overview")
data = response.json()

print(f"Total files: {data['total_files']}")
print(f"Categories: {data['categories']}")
```

## 📊 Dashboard Features

### 📈 Analytics Charts
- **Category Distribution**: Pie chart showing file distribution
- **Activity Timeline**: Line chart of organization activity
- **File Types**: Doughnut chart of file formats
- **Storage Metrics**: Total organized file sizes

### 📋 Recent Activity
- Live feed of newly organized files
- File paths and timestamps
- Category assignments
- Processing status

### 🎨 Design
- Modern, professional interface
- Responsive grid layout
- Smooth animations and transitions
- Dark/light theme support

## 🔧 Configuration

### Environment Variables

```bash
# Database
DATABASE_URL=sqlite:///file_organizer.db

# File paths
DOWNLOADS_PATH=~/Downloads
ORGANIZED_PATH=~/Downloads/Organized

# AI Model
AI_MODEL=all-MiniLM-L6-v2

# Web Server
HOST=127.0.0.1
PORT=8001
```

### Configuration File

Create `config/config.yaml`:

```yaml
database:
  url: "sqlite:///file_organizer.db"

paths:
  downloads: "~/Downloads"
  organized: "~/Downloads/Organized"

ai:
  model: "all-MiniLM-L6-v2"
  threshold: 0.7

web:
  host: "127.0.0.1"
  port: 8001
  debug: true
```

## 🧪 Testing

### Unit Tests

```bash
python -m pytest tests/
```

### Integration Tests

```bash
python -m pytest tests/integration/
```

### Manual Testing

1. Place test files in Downloads folder
2. Run `organizer run`
3. Check organization results
4. Verify database entries

## 🚀 Deployment

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python -c "from file_organizer.database import init_db; init_db()"

EXPOSE 8001
CMD ["uvicorn", "file_organizer.api.main:app", "--host", "0.0.0.0", "--port", "8001"]
```

### Systemd Service

Create `/etc/systemd/system/file-organizer.service`:

```ini
[Unit]
Description=Intelligent File Organizer
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/path/to/file-organizer
ExecStart=/path/to/venv/bin/python -m uvicorn file_organizer.api.main:app --host 127.0.0.1 --port 8001
Restart=always

[Install]
WantedBy=multi-user.target
```

## 🔍 Troubleshooting

### Common Issues

**Files not being processed:**
- Check if watcher is running: `ps aux | grep organizer`
- Verify file permissions
- Check logs in `organizer.log`

**Dashboard not loading:**
- Ensure port 8001 is available
- Check static file serving
- Verify CORS settings

**AI classification failing:**
- Check if sentence-transformers is installed
- Verify model download
- Check file content extraction

**Database errors:**
- Run database initialization
- Check file permissions
- Verify SQLite installation

### Debug Mode

Enable debug logging:

```bash
export LOG_LEVEL=DEBUG
organizer watch
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Development Setup

```bash
git clone <your-fork-url>
cd file-organizer
python -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
pre-commit install
```

### Code Style

- Follow PEP 8
- Use type hints
- Write comprehensive tests
- Update documentation

## 📈 Roadmap

### Phase 1 (Current)
- ✅ CLI interface
- ✅ AI classification
- ✅ Real-time monitoring
- ✅ Web dashboard
- ✅ Basic analytics

### Phase 2 (Upcoming)
- 🔄 Cloud storage integration
- 🤖 Advanced AI models (LLMs)
- 📱 Mobile app
- 🔍 Advanced search features
- 📊 Predictive analytics

### Phase 3 (Future)
- 🌐 Multi-user support
- 🔐 Enterprise features
- 📈 Machine learning insights
- 🤝 Collaboration tools

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [Sentence Transformers](https://www.sbert.net/) - AI text processing
- [Chart.js](https://www.chartjs.org/) - Beautiful charts
- [Watchdog](https://python-watchdog.readthedocs.io/) - File monitoring

## 📞 Support

- 📧 Email: support@file-organizer.com
- 🐛 Issues: [GitHub Issues](https://github.com/your-repo/issues)
- 📖 Documentation: [Wiki](https://github.com/your-repo/wiki)

---

**Built with ❤️ for efficient file management**
