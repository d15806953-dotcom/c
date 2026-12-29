import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Linux App")
        self.resize(850, 550)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #151515;
            }

            QLabel {
                color: white;
            }

            QPushButton {
                background-color: #292929;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px;
            }

            QPushButton:hover {
                background-color: #444444;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        sidebar = QVBoxLayout()

        title = QLabel("My App")
        title.setStyleSheet("font-size: 25px; font-weight: bold;")

        home = QPushButton("Home")
        about = QPushButton("About")

        sidebar.addWidget(title)
        sidebar.addWidget(home)
        sidebar.addWidget(about)
        sidebar.addStretch()

        content = QVBoxLayout()

        self.heading = QLabel("Welcome!")
        self.heading.setStyleSheet("font-size: 32px;")

        self.description = QLabel("My first Linux desktop application.")

        content.addWidget(self.heading)
        content.addWidget(self.description)
        content.addStretch()

        home.clicked.connect(
            lambda: self.change_page(
                "Welcome!",
                "My first Linux desktop application."
            )
        )

        about.clicked.connect(
            lambda: self.change_page(
                "About",
                "Created with Python and PySide6."
            )
        )

        layout.addLayout(sidebar, 1)
        layout.addLayout(content, 4)

    def change_page(self, heading, description):
        self.heading.setText(heading)
        self.description.setText(description)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())
