import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QLabel
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MythicGraphs Multi Tool")
        self.setWindowIcon(QIcon("channels4_profile.jpg"))
        self.resize(1000, 700)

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


        self.center_layout.addWidget(self.label1)



        #left container
        self.left_container = QWidget()
        self.left_layout = QVBoxLayout(self.left_container)

        
        self.label2 = QLabel("Features: ")
        self.label2.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignVCenter)
        
        self.left_layout.addWidget(self.label2)
        self.left_layout.addStretch()
 

        #left and center container
        self.main_layout.addWidget(self.left_container)
        self.main_layout.addWidget(self.center_container)






def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()





