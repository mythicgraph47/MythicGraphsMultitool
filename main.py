import sys
from PySide6.QtWidgets import QMainWindow, QApplication, QLabel, QWidget, QVBoxLayout
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MythicGraph's Multi Tool")
        self.resize(1000, 680)



        container = QWidget() #creates a widget container
        layout = QVBoxLayout(container) #Q VerticalBox makes the container vertically stack

        label1 = QLabel("Top")
        label1.setAlignment(Qt.AlignmentFlag.AlignCenter) #center alignment instruction
        
        label2 = QLabel("Down")
        label2.setAlignment(Qt.AlignmentFlag.AlignCenter)#center alignment instruction

        layout.addWidget(label1) # adding the labels to the container
        layout.addWidget(label2)

        self.setCentralWidget(container) #setting the container into the center




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
