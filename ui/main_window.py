from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QComboBox,
    QFrame,
    QStackedWidget,
    QProgressBar,
    QMessageBox,
)
from PySide6.QtCore import Qt, QTimer

from core.constants import (
    APP_NAME,
    APP_VERSION,
    WINDOW_MIN_WIDTH,
    WINDOW_MIN_HEIGHT,
    WINDOW_DEFAULT_WIDTH,
    WINDOW_DEFAULT_HEIGHT,
)

from services.media_worker import MediaInfoWorker
from services.url_validator import URLValidator
from ui.widgets.media_preview import MediaPreviewWidget


class MediaVaultWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.media_worker = None
        self.current_media_info = None

        self._closing = False
        self._allow_close = False

        self.setWindowTitle(f"{APP_NAME} - Media Downloader")
        self.resize(WINDOW_DEFAULT_WIDTH, WINDOW_DEFAULT_HEIGHT)
        self.setMinimumSize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        self.setObjectName("MainWindow")

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar)

        self.pages = QStackedWidget()
        self.pages.addWidget(self.create_dashboard())
        self.pages.addWidget(self.create_placeholder("Downloads"))
        self.pages.addWidget(self.create_placeholder("History"))
        self.pages.addWidget(self.create_placeholder("Settings"))

        main_layout.addWidget(self.pages, 1)

    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(235)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 28, 20, 20)
        layout.setSpacing(12)

        logo = QLabel("MediaVault")
        logo.setObjectName("Logo")

        subtitle = QLabel("MEDIA DOWNLOADER")
        subtitle.setObjectName("SidebarSubtitle")

        layout.addWidget(logo)
        layout.addWidget(subtitle)
        layout.addSpacing(35)

        navigation = [
            ("Dashboard", 0),
            ("Downloads", 1),
            ("History", 2),
            ("Settings", 3),
        ]

        self.navigation_buttons = []

        for name, index in navigation:
            button = QPushButton(name)
            button.setObjectName("NavigationButton")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setCheckable(True)

            if index == 0:
                button.setChecked(True)

            button.clicked.connect(
                lambda checked=False, page=index:
                self.change_page(page)
            )

            layout.addWidget(button)
            self.navigation_buttons.append(button)

        layout.addStretch()

        version = QLabel(f"MediaVault v{APP_VERSION}")
        version.setObjectName("VersionLabel")

        layout.addWidget(version)

        return sidebar

    def change_page(self, index):
        self.pages.setCurrentIndex(index)

        for button_index, button in enumerate(
            self.navigation_buttons
        ):
            button.setChecked(button_index == index)

    def create_dashboard(self):
        page = QWidget()
        page.setObjectName("Dashboard")

        layout = QVBoxLayout(page)
        layout.setContentsMargins(38, 32, 38, 30)
        layout.setSpacing(22)

        # Header
        header = QVBoxLayout()
        header.setSpacing(6)

        title = QLabel("Welcome to MediaVault")
        title.setObjectName("PageTitle")

        description = QLabel(
            "Download and organize your media in one place."
        )
        description.setObjectName("PageDescription")

        header.addWidget(title)
        header.addWidget(description)

        layout.addLayout(header)
        layout.addSpacing(10)

        # Download card
        download_card = QFrame()
        download_card.setObjectName("DownloadCard")

        card_layout = QVBoxLayout(download_card)
        card_layout.setContentsMargins(26, 25, 26, 26)
        card_layout.setSpacing(18)

        card_title = QLabel("New Download")
        card_title.setObjectName("SectionTitle")

        card_description = QLabel(
            "Paste a supported media URL to get started."
        )
        card_description.setObjectName("PageDescription")

        card_layout.addWidget(card_title)
        card_layout.addWidget(card_description)

        # URL input
        url_label = QLabel("MEDIA URL")
        url_label.setObjectName("FieldLabel")

        self.url_input = QLineEdit()
        self.url_input.setObjectName("UrlInput")
        self.url_input.setPlaceholderText(
            "Paste your video or audio link here..."
        )
        self.url_input.setMinimumHeight(48)

        card_layout.addWidget(url_label)
        card_layout.addWidget(self.url_input)

        # Format and quality
        options_layout = QHBoxLayout()
        options_layout.setSpacing(18)

        format_layout = QVBoxLayout()
        format_layout.setSpacing(9)

        format_label = QLabel("DOWNLOAD FORMAT")
        format_label.setObjectName("FieldLabel")

        self.format_combo = QComboBox()
        self.format_combo.setObjectName("OptionCombo")
        self.format_combo.addItems([
            "Video (MP4)",
            "Audio (MP3)",
        ])
        self.format_combo.setMinimumHeight(45)

        format_layout.addWidget(format_label)
        format_layout.addWidget(self.format_combo)

        quality_layout = QVBoxLayout()
        quality_layout.setSpacing(9)

        quality_label = QLabel("QUALITY")
        quality_label.setObjectName("FieldLabel")

        self.quality_combo = QComboBox()
        self.quality_combo.setObjectName("OptionCombo")
        self.quality_combo.addItems([
            "Best Available",
            "2160p (4K)",
            "1440p",
            "1080p",
            "720p",
            "480p",
            "360p",
        ])
        self.quality_combo.setCurrentText("1080p")
        self.quality_combo.setMinimumHeight(45)

        quality_layout.addWidget(quality_label)
        quality_layout.addWidget(self.quality_combo)

        options_layout.addLayout(format_layout)
        options_layout.addLayout(quality_layout)

        card_layout.addLayout(options_layout)

        self.format_combo.currentIndexChanged.connect(
            self.update_quality_options
        )

        self.url_input.textChanged.connect(
            self.invalidate_current_media_info
        )

        # Get Media Info button
        self.info_button = QPushButton("Get Media Info")
        self.info_button.setObjectName("DownloadButton")
        self.info_button.setMinimumHeight(50)
        self.info_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.info_button.clicked.connect(
            self.get_media_info
        )

        card_layout.addWidget(self.info_button)

        layout.addWidget(download_card)

        # Media Preview
        self.media_preview = MediaPreviewWidget()
        layout.addWidget(self.media_preview)

        # Status card
        status_card = QFrame()
        status_card.setObjectName("StatusCard")

        status_layout = QVBoxLayout(status_card)
        status_layout.setContentsMargins(24, 22, 24, 22)
        status_layout.setSpacing(12)

        status_title = QLabel("Download Status")
        status_title.setObjectName("SectionTitle")

        self.status_label = QLabel(
            "Ready for your first download."
        )
        self.status_label.setObjectName("StatusLabel")

        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("DownloadProgress")
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(7)

        status_layout.addWidget(status_title)
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.progress_bar)

        layout.addWidget(status_card)

        # Information
        information = QLabel(
            "MediaVault supports authorized media downloads. "
            "Available formats and quality depend on the source."
        )
        information.setObjectName("InformationLabel")
        information.setWordWrap(True)

        layout.addWidget(information)
        layout.addStretch()

        return page

    def invalidate_current_media_info(self):
        if self.current_media_info is None:
            return

        self.current_media_info = None
        self.media_preview.clear()

        self.update_quality_options(
            self.format_combo.currentIndex()
        )

        self.status_label.setText(
            "Media URL changed. Retrieve media information again."
        )

        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)

    def update_quality_options(self, index):
        current_selection = self.quality_combo.currentText()

        self.quality_combo.blockSignals(True)
        self.quality_combo.clear()

        if index == 1:
            self.quality_combo.addItems([
                "Best Available",
                "320 kbps",
                "256 kbps",
                "192 kbps",
                "128 kbps",
            ])

            if current_selection in [
                "Best Available",
                "320 kbps",
                "256 kbps",
                "192 kbps",
                "128 kbps",
            ]:
                self.quality_combo.setCurrentText(
                    current_selection
                )
            else:
                self.quality_combo.setCurrentText("320 kbps")

        else:
            available_qualities = []

            if self.current_media_info:
                available_qualities = (
                    self.current_media_info.get("video_qualities")
                    or []
                )

            if available_qualities:
                sorted_qualities = sorted(
                    set(available_qualities),
                    key=lambda quality: int(
                        str(quality).replace("p", "")
                    ),
                    reverse=True
                )

                self.quality_combo.addItem("Best Available")
                self.quality_combo.addItems(sorted_qualities)

                if current_selection in sorted_qualities:
                    self.quality_combo.setCurrentText(
                        current_selection
                    )
                elif "1080p" in sorted_qualities:
                    self.quality_combo.setCurrentText("1080p")
                else:
                    self.quality_combo.setCurrentIndex(0)

            else:
                self.quality_combo.addItems([
                    "Best Available",
                    "2160p (4K)",
                    "1440p",
                    "1080p",
                    "720p",
                    "480p",
                    "360p",
                ])

                if current_selection in [
                    "Best Available",
                    "2160p (4K)",
                    "1440p",
                    "1080p",
                    "720p",
                    "480p",
                    "360p",
                ]:
                    self.quality_combo.setCurrentText(
                        current_selection
                    )
                else:
                    self.quality_combo.setCurrentText("1080p")

        self.quality_combo.blockSignals(False)

    def get_media_info(self):
        url = self.url_input.text().strip()

        valid, message = URLValidator.validate(url)

        if not valid:
            QMessageBox.warning(
                self,
                "Invalid Media URL",
                message
            )
            self.url_input.setFocus()
            return

        if self._closing:
            return

        if self.media_worker and self.media_worker.isRunning():
            return

        self.current_media_info = None
        self.media_preview.clear()

        self.info_button.setEnabled(False)
        self.info_button.setText(
            "Retrieving Media Information..."
        )

        self.status_label.setText(
            "Connecting to media source..."
        )

        self.progress_bar.setRange(0, 0)

        self.media_worker = MediaInfoWorker(url, self)

        self.media_worker.finished_successfully.connect(
            self.on_media_info_received
        )

        self.media_worker.failed.connect(
            self.on_media_info_failed
        )

        self.media_worker.finished.connect(
            self.on_media_worker_finished
        )

        self.media_worker.start()

    def on_media_info_received(self, media_info):
        self.current_media_info = media_info

        self.media_preview.set_media_info(media_info)

        self.update_quality_options(
            self.format_combo.currentIndex()
        )

        self.status_label.setText(
            "Media information retrieved successfully."
        )

        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(100)

    def on_media_info_failed(self, error):
        self.current_media_info = None
        self.media_preview.clear()

        self.update_quality_options(
            self.format_combo.currentIndex()
        )

        self.status_label.setText(
            "Unable to retrieve media information."
        )

        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)

        QMessageBox.warning(
            self,
            "Media Information Error",
            error
        )

    def on_media_worker_finished(self):
        worker = self.sender()

        if worker:
            worker.deleteLater()

        if self.media_worker is worker:
            self.media_worker = None

        if self._closing:
            return

        self.info_button.setEnabled(True)
        self.info_button.setText("Get Media Info")

    def handle_download(self):
        QMessageBox.information(
            self,
            "MediaVault",
            "The download engine will be implemented "
            "in the next development stage."
        )

    def create_placeholder(self, page_name):
        page = QWidget()
        page.setObjectName("Dashboard")

        layout = QVBoxLayout(page)
        layout.setContentsMargins(38, 32, 38, 30)

        title = QLabel(page_name)
        title.setObjectName("PageTitle")

        description = QLabel(
            f"The {page_name.lower()} section will be developed soon."
        )
        description.setObjectName("PageDescription")

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch()

        return page

    def closeEvent(self, event):
        if self._allow_close:
            event.accept()
            return

        event.ignore()

        if self._closing:
            return

        self._closing = True

        self.setEnabled(False)
        self.status_label.setText(
            "Waiting for background tasks to finish..."
        )

        workers = [
            self.media_worker,
            self.media_preview.thumbnail_worker,
        ]

        for worker in workers:
            if worker and worker.isRunning():
                worker.requestInterruption()

        QTimer.singleShot(
            100,
            self._check_background_workers
        )

    def _check_background_workers(self):
        workers = [
            self.media_worker,
            self.media_preview.thumbnail_worker,
        ]

        active_workers = [
            worker
            for worker in workers
            if worker and worker.isRunning()
        ]

        if active_workers:
            QTimer.singleShot(
                100,
                self._check_background_workers
            )
            return

        self._allow_close = True
        self.close()
