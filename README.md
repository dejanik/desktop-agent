# 🖥️ Desktop Agent - Professional AI Desktop Application

![GitHub](https://img.shields.io/badge/license-Proprietary-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

**Desktop Agent** is a premium desktop application that provides complete offline AI capabilities. All processing occurs locally on your machine with no internet dependency.

## ✨ Core Features

### 🤖 **AI Capabilities**
- **StarCoder2 & DeepSeek Models**: Local text generation and code completion
- **Context Management**: Intelligent conversation history
- **Smart Suggestions**: Project and task recommendations

### 🎤 **Persian Dictation**
- **Vosk Engine**: Professional Persian speech-to-text
- **Real-time Processing**: Convert speech to text instantly
- **High Accuracy**: Optimized for Persian language

### 🛠️ **System Tools**
- **File Operations**: Create, delete, copy, move with approval
- **Excel Processing**: Read, write, analyze spreadsheets
- **ZIP Utilities**: Archive management
- **Project Management**: Task and file organization

### 🔒 **Security Features**
- **Human Approval**: All actions require user confirmation
- **Offline Operation**: No data leaves your machine
- **Controlled Internet**: Temporary access only with approval
- **Local Storage**: SQLite database for all data

## 🖥️ System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **OS** | Windows 10, macOS 10.15, Ubuntu 20.04 | Latest OS version |
| **RAM** | 8 GB | 16 GB |
| **Storage** | 10 GB free space | 20 GB free space |
| **Python** | 3.10+ (included) | 3.11+ |
| **Node.js** | 18+ (included) | 20+ |

## 📦 Installation

### Method 1: Installer (Recommended)
Download the installer for your platform:

| Platform | Installer | Size |
|----------|-----------|------|
| **Windows** | DesktopAgent_Setup.exe | ~2.5 GB |
| **macOS** | DesktopAgent.dmg | ~2.8 GB |
| **Linux** | DesktopAgent.AppImage | ~2.4 GB |

### Method 2: Build from Source
\\\ash
# Clone repository
git clone https://github.com/dejanik/desktop-agent.git
cd desktop-agent

# Install Python dependencies
pip install -r requirements.txt

# Install Node.js dependencies (for UI)
cd src/ui && npm install && cd ../..

# Run the application
python src/main.py
\\\

## 🚀 Quick Start Guide

### First Launch
1. Run the installer
2. Launch Desktop Agent from applications menu
3. Wait for AI models to initialize (5-10 minutes)
4. Start using the application

### Basic Usage
1. **Chat Interface**: Type requests in the chat box
2. **Dictation**: Click microphone for Persian speech-to-text
3. **Actions**: Approve or reject AI suggestions
4. **Tools**: Access file operations and Excel tools

### Example Commands
\\\
"Create a new project folder"
"Start Persian dictation"
"List files in current directory"
"Create an Excel report"
"Zip the project folder"
\\\

## 📁 Project Structure

\\\
desktop-agent/
├── .github/           # GitHub workflows
├── src/              # Source code
│   ├── core_ai/      # AI models (StarCoder2, DeepSeek)
│   ├── agent/        # Main agent logic
│   ├── ui/           # Electron desktop interface
│   └── tests/        # Unit tests
├── models/           # AI model storage
├── data/            # Local database (SQLite)
├── scripts/          # Build and utility scripts
├── docs/            # Documentation
├── examples/        # Usage examples
├── configs/         # Configuration files
├── README.md        # This file
├── requirements.txt # Python dependencies
└── pyproject.toml   # Project configuration
\\\

## 🔧 Development

### Prerequisites
- Python 3.10+
- Node.js 18+
- Git

### Setup Development Environment
\\\ash
# Clone the repository
git clone https://github.com/dejanik/desktop-agent.git
cd desktop-agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Install UI dependencies
cd src/ui && npm install && cd ../..
\\\

### Running Tests
\\\ash
# Run all tests
python -m pytest src/tests/ -v

# Run with coverage
python -m pytest src/tests/ --cov=src --cov-report=html

# Run specific tests
python -m pytest src/tests/test_agent.py -v
\\\

### Building the Application
\\\ash
# Build installer for current platform
python scripts/build_installer.py

# Build for specific platform
python scripts/build_installer.py --platform windows
python scripts/build_installer.py --platform macos
python scripts/build_installer.py --platform linux
\\\

## 📚 Documentation

Complete documentation is available in the \docs/\ directory:

- [Getting Started](docs/getting-started.md) - Installation and basic usage
- [User Guide](docs/user-guide.md) - Complete usage instructions
- [API Reference](docs/api-reference.md) - Backend API documentation
- [Architecture](docs/architecture.md) - System design and components
- [Development Guide](docs/development.md) - Contributing and building

## 🐛 Issue Reporting

Found a bug or have a feature request? Please:

1. Check existing issues on GitHub
2. Create a new issue with detailed information
3. Include steps to reproduce (for bugs)
4. Add screenshots if applicable

## 📄 License

**Proprietary Software** - All Rights Reserved

This software is proprietary and confidential. Unauthorized copying, distribution,
modification, or use of this software is strictly prohibited.

## 📞 Support

For technical support and inquiries:

- **Email**: amir.nikkhah@gmail.com
- **GitHub Issues**: https://github.com/dejanik/desktop-agent/issues
- **Documentation**: Check the \docs/\ directory

## 🙏 Acknowledgments

- [Vosk](https://alphacephei.com/vosk/) for Persian speech recognition
- [Hugging Face](https://huggingface.co/) for AI models
- [Electron](https://www.electronjs.org/) for cross-platform desktop apps
- [PyInstaller](https://pyinstaller.org/) for Python bundling

---

<div align="center">
  <strong>Desktop Agent</strong> - Your Intelligent Desktop Companion<br>
  Developed by Amir Nikkhah (dejanik)
</div>
