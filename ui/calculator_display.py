from PySide6.QtWidgets import QApplication, QWidget, QLabel, QMenu
from PySide6.QtGui import QPixmap, QAction, QPainter, QColor, QPen, QFont, QFontDatabase
from PySide6.QtCore import Qt, QPoint, QPropertyAnimation, QTimer
from ui.retro_button import CalculatorButton

class CalculatorDisplay(QLabel):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setText("0")

        font_id = QFontDatabase.addApplicationFont(
            "assets/fonts/digital-7.ttf"
        )
        family = QFontDatabase.applicationFontFamilies(font_id)[0]

        font = QFont(family, 30)

        self.setFont(font)

        self.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        self.setStyleSheet("""
            QLabel{
                color: #2D3A2F;
                background: transparent;
            }
        """)
        def set_expression(self, expression):
            self.setText(expression)