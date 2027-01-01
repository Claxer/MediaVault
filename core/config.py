import json
from pathlib import Path

from core.constants import BASE_DIR, DOWNLOADS_DIR


class ConfigManager:
    def __init__(self):
        self.config_file = BASE_DIR / "settings.json"

        self.default_settings = {
            "download_directory": str(DOWNLOADS_DIR.resolve()),
            "video_format": "mp4",
            "audio_format": "mp3",
            "video_quality": "1080p",
            "audio_bitrate": "320",
            "theme": "dark",
            "concurrent_downloads": 3,
            "open_folder_after_download": True,
        }

        # Initialize settings before loading or saving.
        self.settings = self.default_settings.copy()

        self.settings = self.load_settings()

    def load_settings(self):
        if not self.config_file.exists():
            self.save_settings()
            return self.settings.copy()

        try:
            with open(
                self.config_file,
                "r",
                encoding="utf-8"
            ) as file:
                saved_settings = json.load(file)

            settings = self.default_settings.copy()
            settings.update(saved_settings)

            return settings

        except (json.JSONDecodeError, OSError):
            self.settings = self.default_settings.copy()
            self.save_settings()
            return self.settings.copy()

    def save_settings(self, settings=None):
        if settings is not None:
            self.settings.update(settings)

        self.config_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            self.config_file,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                self.settings,
                file,
                indent=4
            )

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def set(self, key, value):
        self.settings[key] = value
        self.save_settings()
