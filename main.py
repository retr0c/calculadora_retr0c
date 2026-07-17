from PySide6.QtWidgets import QApplication, QWidget, QLabel, QMenu
from PySide6.QtGui import QPixmap, QAction
from PySide6.QtCore import Qt, QPoint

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
            "Mediano": 0.5,
        }

        # Establecer el tamaño inicial en "Pequeño" (el 100% original)
        self.change_scale(0.5)
        
        self.drag_position = QPoint()

    def change_scale(self, factor):
        """Cambia el tamaño de la ventana escalando hacia arriba desde el tamaño original."""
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

app = QApplication([])
window = CalculatorWindow()
window.show()
app.exec()