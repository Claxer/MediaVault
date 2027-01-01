import sys
from pathlib import Path

# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from services.url_validator import URLValidator


def test_valid_urls():
    urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtu.be/dQw4w9WgXcQ",
        "https://www.youtube.com/shorts/dQw4w9WgXcQ",
        "https://vimeo.com/123456789",
    ]

    for url in urls:
        valid, message = URLValidator.validate(url)
        assert valid, f"{url}: {message}"


def test_invalid_urls():
    urls = [
        "",
        "not-a-url",
        "ftp://youtube.com/watch?v=test",
        "https://example.com/video",
        "https://youtube.com/watch",
    ]

    for url in urls:
        valid, message = URLValidator.validate(url)
        assert not valid, f"Unexpectedly accepted: {url}"


if __name__ == "__main__":
    test_valid_urls()
    test_invalid_urls()

    print("URL VALIDATION TESTS: PASSED")
