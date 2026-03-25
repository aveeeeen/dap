from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QListWidgetItem
from PySide6.QtCore import Qt, Signal
import styling

class BaseScreen(QWidget):
    def __init__(self, name, navigator, mpd_service):
        super().__init__()
        self.name = name
        self.navigator = navigator
        self.mpd_service = mpd_service
        self.handlers = [] # List of UIHandler components
        self.setFixedSize(320, 240)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)

        self.title = QLabel(name.upper())
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setFixedHeight(24)
        self.title.setContentsMargins(0, 0, 0, 0)
        styling.set_style(self.title, styling.label_style(styling.dark))
        self.layout.addWidget(self.title)

    def add_handler(self, handler):
        self.handlers.append(handler)
        if hasattr(handler, 'widget'):
            self.layout.addWidget(handler.widget())
        return handler

    def on_up(self):
        for h in self.handlers: h.on_up()
    
    def on_down(self):
        for h in self.handlers: h.on_down()
        
    def on_left(self):
        for h in self.handlers: h.on_left()
        
    def on_right(self):
        for h in self.handlers: h.on_right()
        
    def on_select(self):
        for h in self.handlers: h.on_select()
