from pathlib import Path

APP_NAME = "MediaVault"
APP_VERSION = "1.0.0"
APP_AUTHOR = "MediaVault"

APP_DESCRIPTION = "Premium Media Downloader"

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

RESOURCES_DIR = BASE_DIR / "resources"
ICONS_DIR = RESOURCES_DIR / "icons"
STYLES_DIR = RESOURCES_DIR / "styles"

DOWNLOADS_DIR = BASE_DIR / "downloads"

# Application settings
DEFAULT_VIDEO_FORMAT = "mp4"
DEFAULT_AUDIO_FORMAT = "mp3"

DEFAULT_VIDEO_QUALITY = "1080p"
DEFAULT_AUDIO_BITRATE = "320"

# Supported formats
VIDEO_FORMATS = ["mp4", "mkv", "webm"]
AUDIO_FORMATS = ["mp3"]

VIDEO_QUALITIES = [
    "Best Available",
    "2160p",
    "1440p",
    "1080p",
    "720p",
    "480p",
    "360p",
]

AUDIO_BITRATES = [
    "320",
    "256",
    "192",
    "128",
]

# Download configuration
MAX_CONCURRENT_DOWNLOADS = 3

DOWNLOAD_TIMEOUT = 30

# Interface configuration
WINDOW_MIN_WIDTH = 1050
WINDOW_MIN_HEIGHT = 700

WINDOW_DEFAULT_WIDTH = 1250
WINDOW_DEFAULT_HEIGHT = 800

# Theme colors
COLORS = {
    "background": "#101114",
    "sidebar": "#15171B",
    "surface": "#1B1E23",
    "surface_hover": "#252930",
    "border": "#2B2F36",
    "text": "#F5F5F7",
    "text_secondary": "#9298A3",
    "accent": "#72A7FF",
    "success": "#65D6A0",
    "error": "#F07178",
}
