from PySide6.QtWidgets import QApplication, QWidget, QLabel, QMenu
from PySide6.QtGui import QPixmap, QAction, QPainter, QColor, QPen, QFont, QFontDatabase
from PySide6.QtCore import Qt, QPoint, QPropertyAnimation, QTimer
from ui.retro_button import CalculatorButton
        
class CalculatorWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.expression = ""
        self.display = QLabel(self)
        self.display.setText("0")

        font_id = QFontDatabase.addApplicationFont(
            "assets/fonts/digital-7.ttf"
        )
        print(font_id)
        family = QFontDatabase.applicationFontFamilies(font_id)[0]

        font = QFont(family, 30)

        self.display.setFont(font)
        self.display.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        self.display.setStyleSheet("""
            QLabel{
                color: #2D3A2F;
                background: transparent;
            }
        """)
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
        self.display_area = {
            "x": 197,
            "y": 226,
            "width": 622,
            "height": 169,
        }
        self.debug_mode = False

        self.create_keyboard_layout()

        if self.debug_mode:
            self.draw_keyboard_area()

        self.change_scale(0.5)
        self.display.raise_()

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
                button.clicked.connect(self.on_button_clicked)
                self.buttons.append(button)
        
    def on_button_clicked(self, text):

        self.expression += text

        self.display.setText(self.expression)
        print(self.display.geometry())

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
        display_x = int(self.display_area["x"] * self.current_scale)
        display_y = int(self.display_area["y"] * self.current_scale)

        display_width = int(self.display_area["width"] * self.current_scale)
        display_height = int(self.display_area["height"] * self.current_scale)

        self.display.setGeometry(
            display_x,
            display_y,
            display_width,
            display_height
        )

        font = self.display.font()
        font.setPointSize(max(12, int(display_height * 0.45)))
        self.display.setFont(font)
        if self.debug_mode:
            self.display_debug.setGeometry(
                display_x,
                display_y,
                display_width,
                display_height
            )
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
        
        self.display_debug = QFrame(self)

        self.display_debug.setStyleSheet("""
        background: rgba(255,0,0,60);
        border:2px solid red;
        """)

        self.display_debug.show()
        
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
            self.display_area["x"] -= paso

        elif event.key() == Qt.Key_Right:
            self.display_area["x"] += paso

        elif event.key() == Qt.Key_Up:
            self.display_area["y"] -= paso

        elif event.key() == Qt.Key_Down:
            self.display_area["y"] += paso
        elif event.key() == Qt.Key_Q:
            self.display_area["width"] += paso

        elif event.key() == Qt.Key_A:
            self.display_area["width"] -= paso

        elif event.key() == Qt.Key_W:
            self.display_area["height"] += paso

        elif event.key() == Qt.Key_S:
            self.display_area["height"] -= paso
            
        self.update_keyboard_layout()
          
        print(
            f'X={self.display_area["x"]} | '
            f'Y={self.display_area["y"]} | '
            f'W={self.display_area["width"]} | '
            f'H={self.display_area["height"]}'
        )
        event.accept()
app = QApplication([])
window = CalculatorWindow()
window.show()
app.exec()
