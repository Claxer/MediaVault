# MediaVault

**A modern desktop media downloader built with Python and PySide6.**

MediaVault is a Windows desktop application designed to provide a clean, organized interface for retrieving media information and, in future development stages, downloading and managing authorized video and audio content.

The project focuses on a minimalist interface, modular architecture, background processing, and a reliable user experience.

---

## Project Status

**Current version:** 1.0.0 (Development)

MediaVault is actively being developed. The application interface and media information retrieval components are implemented, while the actual download engine and library management features remain under development.

## Features

### Implemented

- Modern dark-themed desktop interface.
- Dashboard with URL input and download options.
- Sidebar navigation.
- YouTube and Vimeo URL format validation.
- Media metadata extraction using yt-dlp.
- Video resolution detection.
- Audio format detection.
- Media title, uploader, duration, and source information.
- Background media information retrieval using QThread.
- Asynchronous thumbnail loading.
- Thumbnail fallback when an image cannot be retrieved.
- Dynamic video quality options based on detected media.
- Metadata extraction error handling.
- Basic automated tests.

### Planned

- Video downloading.
- Audio downloading and MP3 conversion.
- Download progress tracking.
- Download cancellation.
- Download queue management.
- Download history.
- Custom download locations.
- Settings and preferences.
- Improved media library management.
- Windows executable packaging.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Core application |
| PySide6 | Desktop interface |
| yt-dlp | Media information extraction and future download functionality |
| Pillow | Image processing |
| SQLite | Planned download history and application data |
| PyInstaller | Planned Windows packaging |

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
├── services/
│   ├── __init__.py
│   ├── url_validator.py
│   ├── media_service.py
│   └── media_worker.py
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
├── resources/
│   └── styles/
│       └── main.qss
│
├── tests/
│   ├── __init__.py
│   ├── test_url_validator.py
│   └── test_media_service.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

### Requirements

- Windows 10 or Windows 11.
- Python 3.14 or a compatible Python version.
- Git.

### 1. Clone the repository

```powershell
git clone https://github.com/Claxer/MediaVault.git
```

### 2. Enter the project directory

```powershell
cd MediaVault
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Run MediaVault

```powershell
python main.py
```

---

## Running Tests

Activate the virtual environment before running tests.

### URL validation tests

```powershell
python .\tests\test_url_validator.py
```

### Media service tests

```powershell
python .\tests\test_media_service.py
```

### Compile application modules

```powershell
python -m py_compile .\main.py .\services\media_service.py .\services\media_worker.py .\ui\main_window.py .\ui\widgets\media_preview.py
```

---

## Development Roadmap

MediaVault is being developed incrementally using Git branches and Pull Requests.

| Stage | Development Goal | Status |
|---|---|---|
| 1 | Project setup and desktop interface | Completed |
| 2 | URL validation | Completed |
| 3 | Media information extraction | Implemented |
| 4 | Media preview and thumbnail loading | Implemented |
| 5 | Dynamic media quality detection | Implemented |
| 6 | Video and audio download engine | Planned |
| 7 | Download progress and cancellation | Planned |
| 8 | Download queue and history | Planned |
| 9 | Settings and customization | Planned |
| 10 | Windows executable packaging | Planned |

---

## Responsible Usage

MediaVault is intended for downloading content that users are legally permitted to save.

Users are responsible for respecting copyright, licensing terms, platform rules, and applicable laws.

MediaVault is not intended to bypass DRM, paywalls, authentication restrictions, or other access controls.

---

## Contributing

Contributions, suggestions, and improvements are welcome.

For development:

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Commit your changes.
5. Submit a Pull Request.

---

## Repository

**GitHub:** https://github.com/Claxer/MediaVault

---

## License

No open-source license has been added yet. All rights are currently reserved by the project owner unless otherwise stated.

---

**MediaVault — Your media, organized.**