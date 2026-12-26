import sys
import os
from PySide6.QtWidgets import QMainWindow, QApplication, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QStackedWidget
from PySide6.QtCore import Qt

from pages import (HomePage, TextToolsPage, PasswordPage, UnitConvertionPage, FileOrganizer)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MythicGraph's Multi Tool \n")
        self.resize(1000, 680)

        #stylesheet importing
        style_path = os.path.join(os.path.dirname(__file__), "style.qss")
        with open (style_path, "r") as f:
            self.setStyleSheet(f.read())

        #main container
        container = QWidget()
        layout = QHBoxLayout(container)

        #left sidebar
        leftContainer = QWidget()
        leftContainer.setFixedWidth(200)
        left_layout = QVBoxLayout(leftContainer)

        btn_home = QPushButton("Home")
        btn_text = QPushButton("Text Utilities")
        btn_password = QPushButton("Password Generator")
        btn_units = QPushButton("Unit Convertor")
        btn_files = QPushButton("File Organizer")

        left_layout.addWidget(btn_home)
        left_layout.addWidget(btn_text)
        left_layout.addWidget(btn_password)
        left_layout.addWidget(btn_units)
        left_layout.addWidget(btn_files)

        left_layout.addStretch()


        

        left_label = QLabel("MythicGraph Foundation")
        left_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(left_label)

        #center

        # page_name = ['Home Page', 'Text Utilities', 'Password Generator', 'Units Coversion', 'File Manager']
        # for name in page_name:
        #     page = QWidget()
        #     page_layout = QVBoxLayout(page)

        #     label = QLabel(name)
        #     page_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        #     page_layout.addWidget(label)

        #     self.pages.addWidget(page)
        self.pages = QStackedWidget()
        self.pages.addWidget(HomePage())
        self.pages.addWidget(TextToolsPage())
        self.pages.addWidget(PasswordPage())
        self.pages.addWidget(UnitConvertionPage())
        self.pages.addWidget(FileOrganizer())

        btn_home.clicked.connect(lambda: self.pages.setCurrentIndex(0))
        btn_text.clicked.connect(lambda: self.pages.setCurrentIndex(1))
        btn_password.clicked.connect(lambda: self.pages.setCurrentIndex(2))
        btn_units.clicked.connect(lambda: self.pages.setCurrentIndex(3))
        btn_files.clicked.connect(lambda: self.pages.setCurrentIndex(4))

        #position
        layout.addWidget(leftContainer)
        layout.addWidget(self.pages, 1)

        self.setCentralWidget(container)

        # rightContainer = QWidget()
        # right_layout = QHBoxLayout(rightContainer)

        # right_label = QLabel("Center")
        # right_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # right_layout.addWidget(right_label)

        # #positions
        # layout.addWidget(leftContainer)
        # layout.addWidget(rightContainer)

        # self.setCentralWidget(container)

        
























        # container = QWidget()
        # layout = QVBoxLayout(container)

        # sidebar_label1 = Qsidebar_Label("Left")
        # sidebar_label1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # sidebar_label2 = Qsidebar_Label("Right")
        # sidebar_label2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # layout.addWidget(sidebar_label1)
        # layout.addWidget(sidebar_label2)

        # self.setCentralWidget(container)
        



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
