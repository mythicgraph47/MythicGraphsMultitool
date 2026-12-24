import sys
from PySide6.QtWidgets import QMainWindow, QApplication, QLabel, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MythicGraph's Multi Tool")
        self.resize(1000, 680)

        #main container
        container = QWidget()
        layout = QHBoxLayout(container)

        #left sidebar
        leftContainer = QWidget()
        leftContainer.setFixedWidth(200)
        left_layout = QHBoxLayout(leftContainer)

        left_label = QLabel("SideBar")
        left_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(left_label)

        #center
        rightContainer = QWidget()
        right_layout = QHBoxLayout(rightContainer)

        right_label = QLabel("Center")
        right_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.addWidget(right_label)

        #positions
        layout.addWidget(leftContainer)
        layout.addWidget(rightContainer)

        self.setCentralWidget(container)

        


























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
