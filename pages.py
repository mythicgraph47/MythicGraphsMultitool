from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit, QFileDialog, QApplication, QSlider, QCheckBox

from PySide6.QtCore import Qt

class HomePage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        label = QLabel("Welkome! This is MythicGraph's Multi Tool"
                       "           Still In Development          ")
        label.setStyleSheet("font-size: 30px;")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

class TextToolsPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        #heading
        heading = QLabel("Text Utilities")
        layout.addWidget(heading)

        #editing area
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Paste or type text here...")
        self.input_text.setMinimumHeight(150)
        layout.addWidget(self.input_text)

        #horizontal buttons
        button_row = QHBoxLayout()

        btn_upper = QPushButton("UpperCase")
        btn_lower = QPushButton("LowerCase")
        btn_save = QPushButton("Save Text")
        btn_erase = QPushButton("Erase All")

        btn_upper.clicked.connect(lambda: self.input_text.setText(self.input_text.toPlainText().upper()))
        btn_lower.clicked.connect(lambda: self.input_text.setText(self.input_text.toPlainText().lower()))
        btn_save.clicked.connect(self.save_text)
        btn_erase.clicked.connect(self.input_text.clear)

        button_row.addWidget(btn_upper)
        button_row.addWidget(btn_lower)
        button_row.addWidget(btn_save)
        button_row.addWidget(btn_erase)
        layout.addLayout(button_row)

    def save_text(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "save text", "", "Text Files (*.txt);;All Files (*)",
        )
        if not file_path:
            return
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(self.input_text.toPlainText())
        

        
class PasswordPage(QWidget):
    def __init__(self):
        #  super().__init__()
        #  layout = QVBoxLayout(self)
        #  label = QLabel("PAGE UNDER CONSTRUCTION")
        #  label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        #  layout.addWidget(label)

        super().__init()
        layout = QVBoxLayout()

        #heading
        heading = QLabel("Password Page")
        layout.addWidget(heading)

        #length row 
        length_row = QHBoxLayout()
        # length_label = QLabel("Length: ")
        # length_row.addWidget(length_label)
        length_row.addWidget(QLabel("Length: "))

        self.length_slider = QSlider(Qt.Orientation.Horizontal)
        self.length_slider.setMinimum(1)
        self.length_slider.setMaximum(64)
        self.length_slider.setValue(16)
        self.length_value = QLabel("16")

        self.length_slider.valueChanged.connect(self.update_length_label)
        length_row.addWidget(self.length_slider)
        length_row.addWidget(self.length_value)
        layout.addLayout(length_row)


        #characters
        self.chk_upper = QCheckBox("Include Uppercase letters: ")
        self.chk_lower = QCheckBox("Include Lowercase letters: ")
        self.chk_digits = QCheckBox("Include Digits: ")
        self.chk_specialchar = QCheckBox("Include Speacial Characters: ")

        self.chk_upper(True)
        self.chk_lower(True)

        layout.addWidget(self.chk_upper)
        layout.addWidget(self.chk_lower)
        layout.addWidget(self.chk_digits)
        layout.addWidget(self.chk_specialchar)

        



        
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

