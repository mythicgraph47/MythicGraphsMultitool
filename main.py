import os
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QPushButton, QStackedWidget              
from PySide6.QtGui import QIcon, QDesktopServices
from PySide6.QtCore import Qt, QUrl

from pages import (file_manage, github_dashb, comp_diagnostics, terminal_run, discord_dashb)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        addStyleSheet = os.path.join(os.path.dirname(__file__), "style.qss")
        with open(addStyleSheet, 'r') as f:
            self.setStyleSheet(f.read())

        self.setWindowTitle("MythicGraphs Multi Tool")
        self.setWindowIcon(QIcon("channels4_profile.jpg"))
        self.resize(1200, 700)

        self.window = QWidget()
        self.setCentralWidget(self.window)
        self.main_layout = QHBoxLayout(self.window)

        #main containers
        self.container = QWidget()
        self.right_layout = QHBoxLayout(self.container)

        self.label = QLabel("Multi Tool")
        
        #right container
        self.center_container = QWidget()
        self.center_layout = QHBoxLayout(self.center_container)

        self.label1 = QLabel("center")
        self.label1.setAlignment(Qt.AlignmentFlag.AlignCenter)


        # self.center_layout.addWidget(self.label1)



        #left container
        self.left_container = QWidget()
        self.left_container.setGeometry(0, 0, 200, 700)
        self.left_container.setFixedWidth(220)
        self.left_layout = QVBoxLayout(self.left_container)

        
        self.label2 = QLabel("Features: ")
        self.label2.setStyleSheet("font-family: Arial; font-weight: bold; color: #ffffff; display: flex; justify-content: center; align-items: center;")
        self.label2.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignHCenter)
        
        self.left_layout.addWidget(self.label2)
        # self.left_layout.addStretch()  #centering the buttons


        #buttons

        self.main_buttons = QWidget()
        self.main_btn_layout = QVBoxLayout(self.main_buttons)

        self.button_file_manage = QPushButton("File Manager")
        self.button_github_dashboard = QPushButton("Github Dashboard")
        self.button_computer_diagnostics = QPushButton("Computer Diagnostics")
        self.button_terminal_runner = QPushButton("Terminal Runner")
        self.button_discord_manager = QPushButton("Discord Manager")

        self.main_btn_layout.addWidget(self.button_file_manage)
        self.main_btn_layout.addWidget(self.button_github_dashboard)
        self.main_btn_layout.addWidget(self.button_computer_diagnostics)
        self.main_btn_layout.addWidget(self.button_terminal_runner)
        self.main_btn_layout.addWidget(self.button_discord_manager)

        # for self.button in self.main_buttons:
        #     self.main_buttons.setStyleSheet("font-family: Courier; font-size: 15px; padding: 12px")

        for x in [self.button_file_manage, self.button_github_dashboard, self.button_computer_diagnostics, self.button_terminal_runner, self.button_discord_manager]:
            x.setStyleSheet(
                "font-family: Segoe UI; font-size: 12px; margin: 2px; padding: 8px; background-color: transparent; color: #ffffff"
            )

            

        #credits buttons

        self.credits_buttons = QWidget()
        self.credits_btn_layout = QVBoxLayout(self.credits_buttons)

        self.button_journal = QPushButton("View Journaling of the project")
        self.button_github_link = QPushButton("MythicGraph47")

        self.credits_btn_layout.addWidget(self.button_journal)
        self.credits_btn_layout.addWidget(self.button_github_link)

        for n in [self.button_journal, self.button_github_link]:
            n.setStyleSheet(
                "font-family: Segoe UI; font-size: 8px; margin: 2px; padding: 8px; background-color: transparent; color: #ffffff"
            )


        # for self.button in self.credits_buttons:
        #     self.main_buttons.setStyleSheet("font-family: Courier; font-size: 15px; padding: 12px;")

        #buttons append
        self.main_layout.addWidget(self.left_container)
        self.main_layout.addWidget(self.center_container)




        #left and center container
        self.left_layout.addWidget(self.main_buttons)
        self.left_layout.addStretch()
        self.left_layout.addWidget(self.credits_buttons)


        #buttons working
        
    #     self.main_buttons.clicked.con6nect(self.button_file_manage)
    #     self.main_buttons.clicked.connect(self.button_github_dashboard)
    #     self.main_buttons.clicked.connect(self.button_computer_diagnostics)
    #     self.main_buttons.clicked.connect(self.button_terminal_runner)
    #     self.main_button.clicked.connect(self.button_discord_manager)


    #     self.credits_buttons.clicked.connect(self.button_journal)
    #     self.credits_buttons.clicked.connect(self.button_github_link)


    # def open_file_manager(self):
    #     self.pages.setCurrentIndex(0)

        self.button_file_manage.clicked.connect(self.open_file_manager)
        self.button_github_dashboard.clicked.connect(self.open_github_dashboard)
        self.button_computer_diagnostics.clicked.connect(self.open_computer_diagnostics)
        self.button_terminal_runner.clicked.connect(self.open_terminal_runner)
        self.button_discord_manager.clicked.connect(self.open_discord_dashboard)

        self.button_journal.clicked.connect(self.open_github)
        self.button_github_link.clicked.connect(self.open_mythicgraph47)

        #stacked widget
        self.pages = QStackedWidget()
        self.file_manager = file_manage()
        self.github_dashboard = github_dashb()
        self.computer_diagnostics = comp_diagnostics()
        self.terminal_runner = terminal_run()
        self.discord_manager = discord_dashb()

        self.pages.addWidget(self.file_manager)
        self.pages.addWidget(self.github_dashboard)
        self.pages.addWidget(self.computer_diagnostics)
        self.pages.addWidget(self.terminal_runner)
        self.pages.addWidget(self.discord_manager)

        self.center_layout.addWidget(self.pages)
        
    def open_file_manager(self):
        self.pages.setCurrentIndex(0)
    def open_github_dashboard(self):
        self.pages.setCurrentIndex(1)
    def open_computer_diagnostics(self):
        self.pages.setCurrentIndex(2)
    def open_terminal_runner(self):
        self.pages.setCurrentIndex(3)
    def open_discord_dashboard(self):
        self.pages.setCurrentIndex(4)

    def open_github(self):
        QDesktopServices.openUrl(QUrl("https://github.com/mythicgraph47/MythicGraphsMultitool"))
    def open_mythicgraph47(self):
        QDesktopServices.openUrl(QUrl("https://www.youtube.com/@mythicgraph47"))












def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()





