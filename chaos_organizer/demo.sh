#!/bin/bash

# 🚀 Intelligent File Organizer - Demo Script
# This script sets up and demonstrates the full system in minutes

set -e

echo "🚀 Intelligent File Organizer - Portfolio Demo"
echo "=============================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_step() {
    echo -e "${BLUE}🔄 $1${NC}"
}

# Check prerequisites
print_step "Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is required but not installed.${NC}"
    exit 1
fi

if ! command -v pip &> /dev/null; then
    echo -e "${RED}❌ pip is required but not installed.${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
if python3 -c 'import sys; exit(0 if sys.version_info >= (3, 8) else 1)'; then
    print_status "Python $PYTHON_VERSION detected"
else
    echo -e "${RED}❌ Python 3.8+ is required. Current version: $PYTHON_VERSION${NC}"
    exit 1
fi

# Setup virtual environment
print_step "Setting up virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_status "Virtual environment created"
else
    print_warning "Virtual environment already exists"
fi

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
print_step "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
print_status "pip upgraded"

# Install dependencies
print_step "Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
pip install -e . > /dev/null 2>&1
print_status "Dependencies installed"

# Initialize database
print_step "Initializing database..."
python3 -c "from file_organizer.database import init_db; init_db()" > /dev/null 2>&1
print_status "Database initialized"

# Create demo files
print_step "Creating demo files..."
mkdir -p demo_files

# Create sample files for demonstration
cat > demo_files/machine_learning_paper.pdf.txt << 'EOF'
Machine Learning: A Comprehensive Survey

Abstract: This paper provides a comprehensive overview of machine learning techniques,
including supervised and unsupervised learning algorithms. We discuss neural networks,
decision trees, and ensemble methods. The paper covers both theoretical foundations
and practical applications in various domains.

Keywords: machine learning, neural networks, supervised learning, unsupervised learning
EOF

cat > demo_files/finance_report.pdf.txt << 'EOF'
Annual Financial Report 2023

Executive Summary: This report presents the financial performance and strategic
initiatives for the fiscal year 2023. Key highlights include revenue growth of 15%,
market expansion into new regions, and successful cost optimization programs.

Financial Highlights:
- Total Revenue: $2.3 billion
- Net Profit: $340 million
- Market Share: 23.5%
- Employee Count: 12,450

Strategic Initiatives:
1. Digital transformation program
2. Sustainable energy investments
3. International market expansion
4. Technology infrastructure upgrade
EOF

cat > demo_files/research_data.csv.txt << 'EOF'
Research Dataset - User Behavior Analysis

This dataset contains anonymized user interaction data collected over a 6-month period.
The data includes user demographics, session information, and behavioral metrics.

Columns:
- user_id: Unique identifier for each user
- age_group: Age category (18-24, 25-34, 35-44, 45+)
- session_duration: Time spent in minutes
- pages_viewed: Number of pages accessed
- device_type: mobile, tablet, desktop
- conversion: Whether user completed target action (0/1)

Statistical Summary:
- Total users: 45,231
- Average session: 12.3 minutes
- Conversion rate: 23.7%
- Most active age group: 25-34
EOF

print_status "Demo files created"

# Run organizer on demo files
print_step "Running file organizer on demo files..."
python3 -c "
from file_organizer.organizer import organize_file
from pathlib import Path
import os

demo_dir = Path('demo_files')
for file_path in demo_dir.glob('*.txt'):
    print(f'Processing: {file_path.name}')
    organize_file(file_path)
"
print_status "Demo files processed"

# Show results
print_step "Displaying results..."
echo ""
echo "📊 ORGANIZATION RESULTS:"
echo "======================="
python3 -c "
from file_organizer.database import get_connection
import sqlite3

conn = get_connection()
cursor = conn.cursor()

# Get total files
cursor.execute('SELECT COUNT(*) FROM files')
total_files = cursor.fetchone()[0]

# Get categories
cursor.execute('SELECT category, COUNT(*) FROM files GROUP BY category ORDER BY COUNT(*) DESC')
categories = cursor.fetchall()

# Get recent files
cursor.execute('SELECT filename, category, created_at FROM files ORDER BY created_at DESC LIMIT 5')
recent = cursor.fetchall()

conn.close()

print(f'📁 Total files processed: {total_files}')
print(f'📂 Categories created: {len(categories)}')
print('')
print('📂 Category Distribution:')
for category, count in categories:
    print(f'  • {category}: {count} files')
print('')
print('📋 Recent Files:')
for filename, category, created_at in recent:
    print(f'  • {filename} → {category}')
"

echo ""
print_info "🎬 DEMO COMPLETE!"
echo ""
echo "🌐 To see the web dashboard:"
echo "   uvicorn file_organizer.api.main:app --host 127.0.0.1 --port 8001"
echo "   open http://127.0.0.1:8001/dashboard"
echo ""
echo "💻 To use the CLI:"
echo "   organizer stats    # View statistics"
echo "   organizer search ML    # Search files"
echo "   organizer watch   # Start real-time monitoring"
echo ""
print_status "Demo setup complete! 🎉"