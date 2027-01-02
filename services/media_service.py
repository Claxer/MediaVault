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
            "socket_timeout": 20,
            "retries": 2,
            "extractor_retries": 2,
            "cachedir": False,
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
                    url.strip(),
                    download=False
                )

            if not info:
                return {
                    "success": False,
                    "error": "The media source returned no information.",
                }

            if info.get("_type") in ("playlist", "multi_video"):
                return {
                    "success": False,
                    "error": "Playlist downloads are not currently supported.",
                }

            formats = info.get("formats") or []

            video_qualities = set()
            audio_formats = set()
            video_formats = []

            for media_format in formats:
                if not isinstance(media_format, dict):
                    continue

                extension = media_format.get("ext")
                height = media_format.get("height")
                video_codec = media_format.get("vcodec")
                audio_codec = media_format.get("acodec")

                has_video = (
                    video_codec is not None
                    and video_codec != "none"
                )

                has_audio = (
                    audio_codec is not None
                    and audio_codec != "none"
                )

                if has_video and height:
                    try:
                        height = int(height)

                        if height <= 0:
                            continue

                        quality = f"{height}p"
                        video_qualities.add(quality)

                        video_formats.append({
                            "format_id": str(
                                media_format.get("format_id", "")
                            ),
                            "height": height,
                            "quality": quality,
                            "extension": extension or "Unknown",
                            "has_audio": has_audio,
                        })

                    except (TypeError, ValueError):
                        continue

                if has_audio and extension:
                    audio_formats.add(str(extension).lower())

            video_formats.sort(
                key=lambda item: item["height"],
                reverse=True
            )

            duration = info.get("duration")

            try:
                duration_seconds = (
                    float(duration) if duration is not None else None
                )
            except (TypeError, ValueError):
                duration_seconds = None

            uploader = (
                info.get("uploader")
                or info.get("channel")
                or info.get("creator")
                or "Unknown Uploader"
            )

            thumbnail = info.get("thumbnail")

            if not isinstance(thumbnail, str):
                thumbnail = None

            if thumbnail and not thumbnail.startswith(("http://", "https://")):
                thumbnail = None

            return {
                "success": True,
                "title": info.get("title") or "Unknown Title",
                "uploader": uploader,
                "duration": self.format_duration(duration_seconds),
                "duration_seconds": duration_seconds,
                "thumbnail": thumbnail,
                "webpage_url": info.get("webpage_url") or url.strip(),
                "video_qualities": sorted(
                    video_qualities,
                    key=lambda quality: int(
                        quality.replace("p", "")
                    ),
                    reverse=True
                ),
                "video_formats": video_formats,
                "audio_formats": sorted(audio_formats),
                "extractor": (
                    info.get("extractor_key")
                    or info.get("extractor")
                    or "Unknown"
                ),
            }

        except yt_dlp.utils.DownloadError as error:
            error_message = str(error).strip()

            if not error_message:
                error_message = "The media source could not be accessed."

            return {
                "success": False,
                "error": f"Media extraction failed: {error_message}",
            }

        except Exception as error:
            return {
                "success": False,
                "error": (
                    "An unexpected error occurred while retrieving "
                    f"media information: {error}"
                ),
            }

    @staticmethod
    def format_duration(seconds):
        if seconds is None:
            return "Unknown"

        try:
            seconds = int(float(seconds))
        except (TypeError, ValueError, OverflowError):
            return "Unknown"

        if seconds < 0:
            return "Unknown"

        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        if hours:
            return f"{hours:02}:{minutes:02}:{seconds:02}"

        return f"{minutes:02}:{seconds:02}"
