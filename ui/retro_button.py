from PySide6.QtWidgets import QApplication, QWidget, QLabel, QMenu, QFrame
from PySide6.QtGui import QPixmap, QAction, QPainter, QColor, QPen, QFont,QCursor
from PySide6.QtCore import Qt, QPoint, QPropertyAnimation, QTimer, Signal


class CalculatorButton(QWidget):
    
    clicked = Signal(str)

    def __init__(self, text, parent=None):
        super().__init__(parent)
        self.text = text
        pixmap = QPixmap("assets/cursors/cursorffk.png")
        pixmap = pixmap.scaled(
            32,
            32,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        cursor = QCursor(pixmap, -1.5, 0)
        self.setCursor(cursor)
        self.label = QLabel(text, self)
        font = QFont("Arial")
        font.setBold(True)

        self.label.setFont(font)
        font = self.label.font()

        font.setPointSize(18)

        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("""
            color: rgb(250,250,250);
            background: transparent;
        """)
        self.pressed = False
      
    def resizeEvent(self, event):
         self.updateLabelPosition()
        
        
    def updateLabelPosition(self):
       
         
        offset_y = 2 if self.pressed else 0

        self.label.setGeometry(
            -2,
            offset_y,
            self.width(),
            self.height()
        )
        
    def setFontSize(self, size):

        font = self.label.font()

        font.setPixelSize(size)

        self.label.setFont(font)
        
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)
        
        
        if self.pressed:
            shadow_offset = 1
            shadow = QColor(40,40,40)
        else:
            shadow_offset = 5
            shadow = QColor(70,70,70)
        painter.setBrush(shadow)

        painter.setPen(Qt.NoPen)

        painter.drawRoundedRect(
            3,
            shadow_offset,
            self.width()-6,
            self.height()-6,
            8,
            8
        )
        
        button = QColor(160,158,150)
        
        painter.setBrush(button)

        face_y = 2 if self.pressed else 0

        painter.drawRoundedRect(
            0,
            face_y,
            self.width()-6,
            self.height()-6,
            8,
            8
        )
        
        light = QPen(QColor(255,255,255,100))

        light.setWidth(2)

        painter.setPen(light)

        if self.pressed:
            brillo = 12
        else:
            brillo = 33

        painter.setBrush(QColor(255,255,255,brillo))
        painter.setPen(Qt.NoPen)

        painter.drawRoundedRect(
            4,
            face_y + 3,
            self.width()-14,
            self.height()//4,
            7,
            7
        )
        
    def mousePressEvent(self, event):
        self.pressed=True
        self.updateLabelPosition()
        self.update()
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        QTimer.singleShot(62, self.releaseButton)
        super().mouseReleaseEvent(event)
        
    def releaseButton(self):
        
        self.pressed = False
        self.updateLabelPosition()
        self.update()
        
        self.clicked.emit(self.text)