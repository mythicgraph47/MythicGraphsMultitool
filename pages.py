from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QHBoxLayout, QMainWindow, QWidget, QFileDialog, QComboBox, QPushButton, QFileSystemModel, QListView, QTextEdit
from PySide6.QtCore import Qt
from pathlib import Path
import os

class file_manage(QWidget):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout(self)
        self.label = QLabel("File Control Panel")
        self.label.setStyleSheet("color: #ffffff;")

        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignTop)
        self.main_layout.addWidget(self.label)

        self.file_manager_box()
        self.tiling_icons()

    #three panels
    #widget1
    def file_manager_box(self):
        self.widget = QWidget()
        self.layout = QVBoxLayout(self.widget)
        self.layout.setAlignment(Qt.AlignmentFlag.AlignBottom)

        self.label = QLabel("File Name: ")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignLeft)
        self.layout.addWidget(self.label)

        self.options = ('Documents', 'Downloads', 'Pictures', 'Desktop')
        self.combo_box = QComboBox()
        self.combo_box.addItems(self.options)
        self.layout.addWidget(self.combo_box)

        #open
        self.open_button = QPushButton('Open')
        self.open_button.clicked.connect(self.launchDialog)
        self.layout.addWidget(self.open_button)

        #cancel
        self.cancel_button = QPushButton('Cancel')
        self.cancel_button.clicked.connect(self.cancelDialog)
        self.layout.addWidget(self.cancel_button)

        self.textbox = QTextEdit()
        self.layout.addWidget(self.textbox)

        self.main_layout.addWidget(self.widget)

    def launchDialog(self):
        selected = self.options.index(self.combo_box.currentText())

        if selected == 0:
            self.take_to_path = self.getDocuments()
        elif selected == 1:
            self.take_to_path = self.getDownloads()
        elif selected == 2:
            self.take_to_path = self.getPictures()
        elif selected == 3:
            self.take_to_path = self.getDesktop()
        else:
            print("Nothing to see.")
            return

        self.view.setRootIndex(self.files.index(str(self.take_to_path)))

    def cancelDialog(self):
        try:
            item = self.view.selectedIndexes()[0]
        except (IndexError, ValueError) as err:
            print("Nothing to see.")
            return

        print(self.files.fileName(item))
        self.close()

    def getDocuments(self):
        self.documents_dir = Path.home() / "Documents"
        os.chdir(self.documents_dir)
        print("Path Residing Currently: ", os.getcwd())
        return self.documents_dir

    def getDownloads(self):
        self.downloads_dir = Path.home() / "Downloads"
        os.chdir(self.downloads_dir)
        print("Path Residing Currently: ", os.getcwd())
        return self.downloads_dir

    def getPictures(self):
        self.pictures_dir = Path.home() / "Pictures"
        os.chdir(self.pictures_dir)
        print("Path Residing Currently: ", os.getcwd())
        return self.pictures_dir

    def getDesktop(self):
        self.desktop_dir = Path.home() / "Desktop"
        os.chdir(self.desktop_dir)
        print("Path Residing Currently: ", os.getcwd())
        return self.desktop_dir

    #widget2
    #tiling icons
    def tiling_icons(self):
        self.widget = QWidget()
        self.layout = QVBoxLayout(self.widget)
        self.label = QLabel('Dolphin Navigation')
        self.label.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.label)

        self.files = QFileSystemModel()
        self.files.setRootPath("")

        self.view = QListView()
        self.view.setModel(self.files)
        self.view.setViewMode(QListView.IconMode)
        self.view.doubleClicked.connect(self.open_folder)
        self.layout.addWidget(self.view)

        self.main_layout.addWidget(self.widget)

    def open_folder(self, index):
        if self.files.isDir(index):
            self.view.setRootIndex(index)


    #widget3
    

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
