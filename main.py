from PySide6.QtWidgets import QApplication, QWidget, QLabel, QMenu
from PySide6.QtGui import QPixmap, QAction, QPainter, QColor, QPen, QFont
from PySide6.QtCore import Qt, QPoint, QPropertyAnimation, QTimer
class CalculatorButton(QWidget):

    def __init__(self, text, parent=None):
        super().__init__(parent)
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
        
class CalculatorWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        
        # Configuración básica (sin bordes del sistema)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Cargar imagen original (Esta será ahora el tamaño mínimo)
        self.original_pixmap = QPixmap("assets/images/carcasav1.0.png")
      
        # Configurar el label que contendrá la imagen
        self.label = QLabel(self)
        self.label.setScaledContents(True)

        # Ajustamos las escalas:
        # Los tamaños crecen progresivamente hacia arriba sin deformarse.
        self.scales = {
            "Pequeño": 0.25,
            "Normal": 0.5,
        }
        
        self.button_layout = [
                ["CE", "C", "⌫", "%"],
                ["(", ")", "√", "÷"],
                ["7", "8", "9", "x"],
                ["4", "5", "6", "-"],
                ["1", "2", "3", "+"],
                ["±", "0", ".", "="],
                ["π", "e", "xʸ", "x!"],
            ] 
        
        self.keyboard_area = {
                "x": 225,
                "y": 582,
                "width": 567,
                "height": 782,
            }
        self.debug_mode = False

        self.create_keyboard_layout()

        if self.debug_mode:
            self.draw_keyboard_area()

        self.change_scale(0.5)

        self.setFocusPolicy(Qt.StrongFocus)

        self.drag_position = QPoint()

    def change_scale(self, factor):
        
        self.current_scale = factor
        new_width = int(self.original_pixmap.width() * factor)
        new_height = int(self.original_pixmap.height() * factor)
        
        # Redimensionar la ventana y el label para que coincidan perfectamente
        self.resize(new_width, new_height)
        self.label.resize(new_width, new_height)
        
        # Escalar la imagen con un filtro suave para evitar pixelado al agrandarla
        scaled_pixmap = self.original_pixmap.scaled(
            new_width, 
            new_height, 
            Qt.IgnoreAspectRatio,  
            Qt.SmoothTransformation
        )
        self.label.setPixmap(scaled_pixmap)
        if hasattr(self, "buttons"):
            self.update_keyboard_layout()
        self.setFocus()
        
    def create_keyboard_layout(self):
        self.buttons = []
        
      
        for row, line in enumerate(self.button_layout):
            for col, text in enumerate(line):
            
                button = CalculatorButton(text, self)
              
                self.buttons.append(button)
        
        
     

    def update_keyboard_layout(self):
        BUTTON_WIDTH = 0.60
        BUTTON_HEIGHT = 0.58
        keyboard_x = int(self.keyboard_area["x"] * self.current_scale)
        keyboard_y = int(self.keyboard_area["y"] * self.current_scale)

        keyboard_width = int(self.keyboard_area["width"] * self.current_scale)
        keyboard_height = int(self.keyboard_area["height"] * self.current_scale)
        
        rows = len(self.button_layout)
        cols = len(self.button_layout[0])
        
        cell_width = keyboard_width // cols
        cell_height = keyboard_height // rows
        
        button_width = int(cell_width * BUTTON_WIDTH)
        button_height = int(cell_height * BUTTON_HEIGHT)
        font_size = max(10, int(button_height * 0.48))
        
        margin_x = (cell_width - button_width) // 2
        margin_y = (cell_height - button_height) // 2
        index = 0
        for row, line in enumerate(self.button_layout):
            for col, text in enumerate(line):
                
                button = self.buttons[index]
                x = keyboard_x + col * cell_width
                y = keyboard_y + row * cell_height
                button.setFontSize(font_size)
                button.setGeometry(
                    x + margin_x,
                    y + margin_y,
                    button_width,
                    button_height
                )
                index += 1
        if self.debug_mode:
            self.debug_area.setGeometry(
                keyboard_x,
                keyboard_y,
                keyboard_width,
                keyboard_height
            )
    def draw_keyboard_area(self):
        from PySide6.QtWidgets import QFrame

        self.debug_area = QFrame(self)

        self.debug_area.setStyleSheet("""
            background: rgba(0,255,0,40);
            border: 2px solid lime;
        """)

        self.debug_area.show()
        
    def contextMenuEvent(self, event):
        """Crea el menú de tamaños con clic derecho."""
        menu = QMenu(self)
        
        # Estilo visual inmersivo para el menú contextual
        menu.setStyleSheet("""
            QMenu {
                background-color: #121212;
                color: #ffffff;
                border: 1px solid #ff007f; /* Borde con un toque neón retro */
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 12px;
                padding: 5px;
            }
            QMenu::item {
                padding: 6px 20px;
                background-color: transparent;
            }
            QMenu::item:selected {
                background-color: #ff007f;
                color: #000000;
                font-weight: bold;
            }
        """)

        # Añadir las opciones de tamaño reestructuradas
        for name, factor in self.scales.items():
            action = QAction(name, self)
            action.triggered.connect(lambda checked=False, f=factor: self.change_scale(f))
            menu.addAction(action)

        menu.addSeparator()
        
        close_action = QAction("Salir", self)
        close_action.triggered.connect(self.close)
        menu.addAction(close_action)

        menu.exec(event.globalPos())

    # --- Lógica de arrastre de ventana ---
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
    
    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)       
    
    def keyPressEvent(self, event):
        if not self.debug_mode:
              return

        paso = 1

        if event.modifiers() & Qt.ShiftModifier:
            paso = 10

        if event.key() == Qt.Key_Left:
            self.keyboard_area["x"] -= paso

        elif event.key() == Qt.Key_Right:
            self.keyboard_area["x"] += paso

        elif event.key() == Qt.Key_Up:
            self.keyboard_area["y"] -= paso

        elif event.key() == Qt.Key_Down:
            self.keyboard_area["y"] += paso
        elif event.key() == Qt.Key_Q:
            self.keyboard_area["width"] += paso

        elif event.key() == Qt.Key_A:
            self.keyboard_area["width"] -= paso

        elif event.key() == Qt.Key_W:
            self.keyboard_area["height"] += paso

        elif event.key() == Qt.Key_S:
            self.keyboard_area["height"] -= paso
            
        self.update_keyboard_layout()
          
        print(
            f'X={self.keyboard_area["x"]} | '
            f'Y={self.keyboard_area["y"]} | '
            f'W={self.keyboard_area["width"]} | '
            f'H={self.keyboard_area["height"]}'
        )
        event.accept()
app = QApplication([])
window = CalculatorWindow()
window.show()
app.exec()
