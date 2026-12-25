from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit

from PySide6.QtCore import Qt

class HomePage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        label = QLabel("Welkome!")
        label.setStyleSheet("font-size: 30px; font-weight: bold;")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

class TextToolsPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        

    def update_stats(self):
        text = self.input_text.toPlainText()
        word_count = len(text.split())
        char_count = len(text)
        self.stats_label.setText(f"Words: {word_count} | Characters: {char_count}")

class PasswordPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        label = QLabel("PAGE UNDER CONSTRUCTION")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

class UnitConvertionPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        label = QLabel("PAGE UNDER CONSTRUCTION")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

class FileOrganizer(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        label = QLabel("PAGE UNDER CONSTRUCTION")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

