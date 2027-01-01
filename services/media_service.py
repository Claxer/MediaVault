import yt_dlp

from services.url_validator import URLValidator


class MediaService:
    def __init__(self):
        self.options = {
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "skip_download": True,
            "ignoreerrors": False,
        }

    def get_media_info(self, url):
        valid, message = URLValidator.validate(url)

        if not valid:
            return {
                "success": False,
                "error": message,
            }

        try:
            with yt_dlp.YoutubeDL(self.options) as downloader:
                info = downloader.extract_info(
                    url,
                    download=False
                )

            if not info:
                return {
                    "success": False,
                    "error": "Unable to retrieve media information.",
                }

            formats = info.get("formats", [])

            video_qualities = set()
            audio_formats = set()

            for media_format in formats:
                height = media_format.get("height")
                extension = media_format.get("ext")
                audio_codec = media_format.get("acodec")
                video_codec = media_format.get("vcodec")

                if height and video_codec != "none":
                    video_qualities.add(f"{height}p")

                if audio_codec and audio_codec != "none":
                    if extension:
                        audio_formats.add(extension)

            duration = info.get("duration")

            return {
                "success": True,
                "title": info.get("title", "Unknown Title"),
                "uploader": info.get("uploader") or info.get(
                    "channel",
                    "Unknown Uploader"
                ),
                "duration": self.format_duration(duration),
                "duration_seconds": duration,
                "thumbnail": info.get("thumbnail"),
                "webpage_url": info.get("webpage_url", url),
                "video_qualities": sorted(
                    video_qualities,
                    key=lambda quality: int(quality.replace("p", "")),
                    reverse=True
                ),
                "audio_formats": sorted(audio_formats),
                "extractor": info.get("extractor_key", "Unknown"),
            }

        except yt_dlp.utils.DownloadError as error:
            return {
                "success": False,
                "error": f"Media extraction failed: {error}",
            }

        except Exception as error:
            return {
                "success": False,
                "error": f"Unexpected error: {error}",
            }

    @staticmethod
    def format_duration(seconds):
        if seconds is None:
            return "Unknown"

        seconds = int(seconds)

        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        if hours:
            return f"{hours:02}:{minutes:02}:{seconds:02}"

        return f"{minutes:02}:{seconds:02}"
