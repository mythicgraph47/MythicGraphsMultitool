from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QHBoxLayout, QMainWindow, QWidget, QFileDialog, QComboBox
from PySide6.QtCore import Qt

class file_manage(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("File Manager")
        self.label.setStyleSheet("color: #ffffff;")

        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.label)

        self.options = ()











class github_dashb(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Github Dashboard")
        self.layout.addWidget(self.label)


class comp_diagnostics(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Computer Diagnostics")
        self.layout.addWidget(self.label)


class terminal_run(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Terminal Runner")
        self.layout.addWidget(self.label)

class discord_dashb(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Discord Dashboard")
        self.layout.addWidget(self.label)