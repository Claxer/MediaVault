import sys

from PySide6.QtWidgets import QApplication

from core.constants import APP_NAME, COLORS, STYLES_DIR
from ui.main_window import MediaVaultWindow


def main():
    app = QApplication(sys.argv)

    app.setApplicationName(APP_NAME)
    app.setOrganizationName("MediaVault")

    stylesheet_path = STYLES_DIR / "main.qss"

    if stylesheet_path.exists():
        with open(
            stylesheet_path,
            "r",
            encoding="utf-8"
        ) as file:
            app.setStyleSheet(file.read())

    window = MediaVaultWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
