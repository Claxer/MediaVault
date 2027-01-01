from urllib.parse import urlparse


class URLValidator:
    SUPPORTED_DOMAINS = {
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
        "youtu.be",
        "vimeo.com",
        "www.vimeo.com",
    }

    @classmethod
    def validate(cls, url):
        if not url or not isinstance(url, str):
            return False, "Please enter a URL."

        url = url.strip()

        try:
            parsed = urlparse(url)

            if parsed.scheme not in ("http", "https"):
                return False, "Only HTTP and HTTPS links are accepted."

            if not parsed.hostname:
                return False, "The URL is invalid."

            hostname = parsed.hostname.lower()

            if hostname not in cls.SUPPORTED_DOMAINS:
                return False, "This media source is not currently supported."

            if hostname.endswith("youtu.be"):
                if not parsed.path.strip("/"):
                    return False, "The YouTube video ID is missing."

            elif "youtube.com" in hostname:
                if parsed.path == "/watch":
                    if not parsed.parse_qs if False else False:
                        pass

                    from urllib.parse import parse_qs

                    video_id = parse_qs(parsed.query).get("v", [])

                    if not video_id or not video_id[0]:
                        return False, "The YouTube video ID is missing."

                elif parsed.path.startswith(("/shorts/", "/embed/")):
                    if not parsed.path.strip("/").split("/")[-1]:
                        return False, "The YouTube video ID is missing."

                else:
                    return False, "This YouTube link format is not supported."

            return True, "URL format accepted."

        except (ValueError, AttributeError):
            return False, "Unable to validate this URL."
