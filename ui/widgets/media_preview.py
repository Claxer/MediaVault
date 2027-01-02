from urllib.request import Request, urlopen

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)


class ThumbnailWorker(QThread):
    thumbnail_loaded = Signal(bytes)
    thumbnail_failed = Signal()

    def __init__(self, url, parent=None):
        super().__init__(parent)
        self.url = url

    def run(self):
        try:
            request = Request(
                self.url,
                headers={
                    "User-Agent": "Mozilla/5.0 MediaVault/1.0"
                }
            )

            with urlopen(request, timeout=10) as response:
                content_type = response.headers.get(
                    "Content-Type", ""
                )

                if not content_type.startswith("image/"):
                    self.thumbnail_failed.emit()
                    return

                image_data = response.read(5 * 1024 * 1024 + 1)

            if not image_data or len(image_data) > 5 * 1024 * 1024:
                self.thumbnail_failed.emit()
                return

            self.thumbnail_loaded.emit(image_data)

        except Exception:
            self.thumbnail_failed.emit()


class MediaPreviewWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.thumbnail_worker = None
        self.thumbnail_request_id = 0

        self.setObjectName("MediaPreview")
        self.setFrameShape(QFrame.Shape.NoFrame)

        self.create_ui()
        self.setVisible(False)

    def create_ui(self):
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(18, 18, 18, 18)
        self.main_layout.setSpacing(18)

        self.thumbnail = QLabel("MEDIA")
        self.thumbnail.setObjectName("MediaThumbnail")
        self.thumbnail.setFixedSize(180, 110)
        self.thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.thumbnail.setScaledContents(False)

        self.main_layout.addWidget(self.thumbnail)

        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(8)

        self.title_label = QLabel("Media Title")
        self.title_label.setObjectName("MediaTitle")
        self.title_label.setWordWrap(True)

        self.uploader_label = QLabel("Uploader")
        self.uploader_label.setObjectName("MediaSecondary")

        self.duration_label = QLabel("Duration: Unknown")
        self.duration_label.setObjectName("MediaSecondary")

        self.source_label = QLabel("Source: Unknown")
        self.source_label.setObjectName("MediaSecondary")

        self.quality_label = QLabel("Available qualities: Unknown")
        self.quality_label.setObjectName("MediaSecondary")
        self.quality_label.setWordWrap(True)

        self.formats_label = QLabel("Audio formats: Unknown")
        self.formats_label.setObjectName("MediaSecondary")
        self.formats_label.setWordWrap(True)

        self.info_layout.addWidget(self.title_label)
        self.info_layout.addWidget(self.uploader_label)
        self.info_layout.addWidget(self.duration_label)
        self.info_layout.addWidget(self.source_label)
        self.info_layout.addWidget(self.quality_label)
        self.info_layout.addWidget(self.formats_label)
        self.info_layout.addStretch()

        self.main_layout.addLayout(self.info_layout, 1)

    def set_media_info(self, media_info):
        if not media_info or not media_info.get("success"):
            self.clear()
            return

        self.thumbnail_request_id += 1
        request_id = self.thumbnail_request_id

        self.thumbnail.setPixmap(QPixmap())
        self.thumbnail.setText("LOADING")

        self.title_label.setText(
            media_info.get("title") or "Unknown Title"
        )

        self.uploader_label.setText(
            media_info.get("uploader") or "Unknown Uploader"
        )

        self.duration_label.setText(
            f"Duration: {media_info.get('duration', 'Unknown')}"
        )

        self.source_label.setText(
            f"Source: {media_info.get('extractor', 'Unknown')}"
        )

        qualities = media_info.get("video_qualities") or []

        self.quality_label.setText(
            "Available qualities: "
            + (", ".join(qualities) if qualities else "Unknown")
        )

        formats = media_info.get("audio_formats") or []

        self.formats_label.setText(
            "Audio formats: "
            + (", ".join(formats) if formats else "Unknown")
        )

        self.setVisible(True)

        thumbnail_url = media_info.get("thumbnail")

        if thumbnail_url:
            self.load_thumbnail(thumbnail_url, request_id)
        else:
            self.thumbnail.setText("MEDIA")

    def load_thumbnail(self, url, request_id):
        if (
            self.thumbnail_worker
            and self.thumbnail_worker.isRunning()
        ):
            self.thumbnail_worker.requestInterruption()

        worker = ThumbnailWorker(url, self)
        self.thumbnail_worker = worker

        worker.thumbnail_loaded.connect(
            lambda data, current_id=request_id:
            self.on_thumbnail_loaded(data, current_id)
        )

        worker.thumbnail_failed.connect(
            lambda current_id=request_id:
            self.on_thumbnail_failed(current_id)
        )

        worker.finished.connect(worker.deleteLater)
        worker.finished.connect(
            lambda current=worker:
            self.clear_thumbnail_worker(current)
        )

        worker.start()

    def on_thumbnail_loaded(self, image_data, request_id):
        if request_id != self.thumbnail_request_id:
            return

        pixmap = QPixmap()

        if not pixmap.loadFromData(image_data):
            self.on_thumbnail_failed(request_id)
            return

        scaled_pixmap = pixmap.scaled(
            self.thumbnail.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.thumbnail.setPixmap(scaled_pixmap)
        self.thumbnail.setText("")

    def on_thumbnail_failed(self, request_id):
        if request_id != self.thumbnail_request_id:
            return

        self.thumbnail.setPixmap(QPixmap())
        self.thumbnail.setText("MEDIA")

    def clear_thumbnail_worker(self, worker):
        if self.thumbnail_worker is worker:
            self.thumbnail_worker = None

    def clear(self):
        self.thumbnail_request_id += 1

        if (
            self.thumbnail_worker
            and self.thumbnail_worker.isRunning()
        ):
            self.thumbnail_worker.requestInterruption()

        self.thumbnail.setPixmap(QPixmap())
        self.thumbnail.setText("MEDIA")

        self.title_label.setText("Media Title")
        self.uploader_label.setText("Uploader")
        self.duration_label.setText("Duration: Unknown")
        self.source_label.setText("Source: Unknown")
        self.quality_label.setText("Available qualities: Unknown")
        self.formats_label.setText("Audio formats: Unknown")

        self.setVisible(False)
