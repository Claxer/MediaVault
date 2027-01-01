from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)


class MediaPreviewWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("MediaPreview")
        self.setFrameShape(QFrame.Shape.NoFrame)

        self.create_ui()
        self.setVisible(False)

    def create_ui(self):
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(18, 18, 18, 18)
        self.main_layout.setSpacing(18)

        # Thumbnail placeholder
        self.thumbnail = QLabel("MEDIA")
        self.thumbnail.setObjectName("MediaThumbnail")
        self.thumbnail.setFixedSize(180, 110)
        self.thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.main_layout.addWidget(self.thumbnail)

        # Media information
        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(8)

        self.title_label = QLabel("Media Title")
        self.title_label.setObjectName("MediaTitle")
        self.title_label.setWordWrap(True)

        self.uploader_label = QLabel("Uploader")
        self.uploader_label.setObjectName("MediaSecondary")

        self.duration_label = QLabel("Duration: Unknown")
        self.duration_label.setObjectName("MediaSecondary")

        self.quality_label = QLabel("Available qualities: Unknown")
        self.quality_label.setObjectName("MediaSecondary")
        self.quality_label.setWordWrap(True)

        self.formats_label = QLabel("Audio formats: Unknown")
        self.formats_label.setObjectName("MediaSecondary")
        self.formats_label.setWordWrap(True)

        self.info_layout.addWidget(self.title_label)
        self.info_layout.addWidget(self.uploader_label)
        self.info_layout.addWidget(self.duration_label)
        self.info_layout.addWidget(self.quality_label)
        self.info_layout.addWidget(self.formats_label)
        self.info_layout.addStretch()

        self.main_layout.addLayout(self.info_layout, 1)

    def set_media_info(self, media_info):
        if not media_info or not media_info.get("success"):
            self.clear()
            return

        self.title_label.setText(
            media_info.get("title", "Unknown Title")
        )

        self.uploader_label.setText(
            media_info.get("uploader", "Unknown Uploader")
        )

        self.duration_label.setText(
            f"Duration: {media_info.get('duration', 'Unknown')}"
        )

        qualities = media_info.get("video_qualities", [])

        self.quality_label.setText(
            "Available qualities: "
            + (", ".join(qualities) if qualities else "Unknown")
        )

        formats = media_info.get("audio_formats", [])

        self.formats_label.setText(
            "Audio formats: "
            + (", ".join(formats) if formats else "Unknown")
        )

        self.setVisible(True)

    def clear(self):
        self.title_label.setText("Media Title")
        self.uploader_label.setText("Uploader")
        self.duration_label.setText("Duration: Unknown")
        self.quality_label.setText("Available qualities: Unknown")
        self.formats_label.setText("Audio formats: Unknown")

        self.setVisible(False)
