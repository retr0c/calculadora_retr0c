from PySide6.QtWidgets import  QLabel
from PySide6.QtGui import  QFont, QFontDatabase
from PySide6.QtCore import Qt


class CalculatorDisplay(QLabel):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.raise_()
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
        
    def update_geometry(self, display_x, display_y, width, height):
            self.setGeometry(
                display_x,
                display_y,
                width,
                height
            )

            font = self.font()
            font.setPointSize(max(12, int(height * 0.45)))
            self.setFont(font)