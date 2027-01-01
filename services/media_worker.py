from PySide6.QtCore import QThread, Signal

from services.media_service import MediaService


class MediaInfoWorker(QThread):
    finished_successfully = Signal(dict)
    failed = Signal(str)

    def __init__(self, url, parent=None):
        super().__init__(parent)

        self.url = url
        self.media_service = MediaService()

    def run(self):
        try:
            result = self.media_service.get_media_info(
                self.url
            )

            if result.get("success"):
                self.finished_successfully.emit(result)
            else:
                self.failed.emit(
                    result.get(
                        "error",
                        "Unable to retrieve media information."
                    )
                )

        except Exception as error:
            self.failed.emit(str(error))
