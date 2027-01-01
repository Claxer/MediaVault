import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from services.media_service import MediaService


def test_duration_formatting():
    assert MediaService.format_duration(65) == "01:05"
    assert MediaService.format_duration(3600) == "01:00:00"
    assert MediaService.format_duration(3665) == "01:01:05"
    assert MediaService.format_duration(None) == "Unknown"

    print("DURATION FORMATTING TEST: PASSED")


def test_invalid_url():
    service = MediaService()

    result = service.get_media_info(
        "https://example.com/invalid"
    )

    assert result["success"] is False
    assert "error" in result

    print("INVALID URL TEST: PASSED")


if __name__ == "__main__":
    test_duration_formatting()
    test_invalid_url()

    print("MEDIA SERVICE TESTS: PASSED")
