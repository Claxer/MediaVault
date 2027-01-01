# MediaVault

**Premium Media Downloader built with Python and PySide6**

MediaVault is a modern desktop application designed to provide a clean and convenient environment for retrieving media information and managing media downloads.

Built with Python and PySide6, MediaVault focuses on a minimalist interface, modular architecture, and a user-friendly experience.

**Project Status:** In Development

---

## Overview

MediaVault aims to provide an all-in-one desktop experience for authorized video and audio downloads.

The application is being developed with a focus on:

- Modern and minimalist user interface.
- Video and audio media support.
- Media information extraction.
- Available quality detection.
- Background processing.
- Download management.
- Local media organization.

---

## Features

### Implemented

- **Modern Desktop Interface** – Premium dark-themed interface built with PySide6.
- **Dashboard** – Centralized interface for media URL input and download options.
- **URL Validation** – Validates supported YouTube and Vimeo URL formats.
- **Media Information Extraction** – Uses yt-dlp to retrieve available media metadata.
- **Media Preview Widget** – Displays media title, uploader, duration, available video qualities, and audio formats.
- **Background Processing** – Uses QThread to retrieve media information without blocking the interface.
- **Application Configuration** – JSON-based settings management.
- **Navigation System** – Dashboard, Downloads, History, and Settings sections.
- **Unit Tests** – Initial tests for URL validation and media service functionality.

### Planned Features

- Actual video and audio downloading.
- Video thumbnail previews.
- Improved media quality detection.
- MP4, MKV, WebM, and MP3 format support.
- Download progress tracking.
- Download queue management.
- Concurrent downloads.
- Download history.
- Custom download directories.
- Application settings and preferences.
- Error handling and download recovery.
- Windows executable packaging.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Core application development |
| PySide6 | Desktop graphical interface |
| yt-dlp | Media information extraction and planned downloading |
| FFmpeg | Planned media processing and conversion |
| SQLite | Planned download history and data management |
| QThread | Background processing |
| Git & GitHub | Version control and project management |
| PyInstaller | Planned Windows application packaging |

---

## Project Structure

```text
MediaVault/
│
├── core/
│   ├── __init__.py
│   ├── config.py
│   └── constants.py
│
├── database/
│   └── __init__.py
│
├── resources/
│   └── styles/
│       └── main.qss
│
├── services/
│   ├── __init__.py
│   ├── media_service.py
│   ├── media_worker.py
│   └── url_validator.py
│
├── tests/
│   ├── __init__.py
│   ├── test_media_service.py
│   └── test_url_validator.py
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   │
│   ├── pages/
│   │   └── __init__.py
│   │
│   └── widgets/
│       ├── __init__.py
│       └── media_preview.py
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## Installation

### Requirements

- Windows 10 or Windows 11.
- Python 3.14 or compatible Python version.
- Git.
- FFmpeg (planned for media processing functionality).

### 1. Clone the repository

```bash
git clone https://github.com/Claxer/MediaVault.git
```

### 2. Navigate to the project directory

```bash
cd MediaVault
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run MediaVault

```bash
python main.py
```

---

## Running Tests

Run the URL validation tests:

```bash
python tests/test_url_validator.py
```

Run the media service tests:

```bash
python tests/test_media_service.py
```

These initial tests verify URL validation, duration formatting, and invalid URL handling. They do not yet verify successful online media extraction or actual downloads.

---

## Development Roadmap

MediaVault is being developed progressively.

| Development Stage | Status |
|---|---|
| Project initialization | Completed |
| Core configuration | Completed |
| Desktop interface | Completed |
| URL validation | Completed |
| Media information service | Initial implementation |
| Background media processing | Completed |
| Media preview interface | Initial implementation |
| Thumbnail loading | Planned |
| Download engine | Planned |
| Download queue | Planned |
| Download history | Planned |
| Settings expansion | Planned |
| Windows executable | Planned |

---

## Responsible Usage

MediaVault is intended for downloading content that is legally available for download or that the user has permission to save.

Users are responsible for complying with applicable copyright laws, platform terms of service, and content ownership requirements.

MediaVault is not intended to bypass DRM, paywalls, or other access restrictions.

---

## Contributing

MediaVault is an evolving project, and improvements are welcome.

Contributions may include:

- Bug reports.
- Feature suggestions.
- Interface improvements.
- Performance optimizations.
- Code improvements.
- Documentation updates.

Please open an issue or submit a pull request through GitHub.

---

## License

No license has been added yet. Licensing terms will be established in a future development stage.

---

## Project Information

**Project:** MediaVault  
**Developer:** Claxer  
**Repository:** https://github.com/Claxer/MediaVault  
**Version:** 1.0.0  
**Status:** In Development

---

*MediaVault — A cleaner way to manage your media.*
