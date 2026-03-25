from PySide6.QtWidgets import QWidget, QGridLayout, QPushButton
from PySide6.QtCore import QSize

class ControllerWidget(QWidget):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        
        # Layout matching the schematic in the original main.py
        layout = QGridLayout()
        layout.setSpacing(5)
        
        buttons = {
            "home": (0, 0), "back": (0, 2),
            "up": (2, 1),
            "left": (3, 0), "select": (3, 1), "right": (3, 2),
            "down": (4, 1),
            "exit": (4, 4)
        }

        for name, pos in buttons.items():
            btn = QPushButton(name.upper())
            btn.setFixedSize(60, 40)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #f0f0f0;
                    border: 1px solid #ccc;
                    border-radius: 5px;
                    font-weight: bold;
                }
                QPushButton:pressed {
                    background-color: #ddd;
                }
            """)
            btn.clicked.connect(lambda checked, n=name: self.callback(n))
            layout.addWidget(btn, *pos)

        self.setLayout(layout)
