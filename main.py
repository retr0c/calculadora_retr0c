from PySide6.QtWidgets import QApplication, QWidget, QLabel, QMenu
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QPoint

app = QApplication()

class CalculatorWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.label = QLabel(self)

        self.pixmap = QPixmap("assets/images/carcasav1.0.png")

        self.label.setPixmap(self.pixmap)

        self.setWindowTitle("Calculadora Retr0c")
        
        self.setFixedSize(self.pixmap.size())
        
        self.drag_position = QPoint()
        
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
    
    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)       



window = CalculatorWindow()

window.show()

app.exec()


