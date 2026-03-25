from PySide6.QtWidgets import QStackedWidget
from PySide6.QtCore import QObject, Signal

class Navigator(QObject):
    theme_changed = Signal(str)

    def __init__(self, stack_widget: QStackedWidget):
        super().__init__()
        self.stack = stack_widget
        self.history = []

    def navigate_to(self, widget):
        if self.stack.currentWidget():
            self.history.append(self.stack.currentWidget())
        
        self.stack.addWidget(widget)
        self.stack.setCurrentWidget(widget)

    def back(self):
        if self.history:
            prev_widget = self.history.pop()
            # Remove the current widget if it's not in history
            current = self.stack.currentWidget()
            self.stack.setCurrentWidget(prev_widget)
            self.stack.removeWidget(current)
            current.deleteLater()
            return True
        return False

    def home(self):
        while len(self.history) > 0:
            self.back()

    def current_screen(self):
        return self.stack.currentWidget()

    def set_theme(self, theme):
        self.theme_changed.emit(theme)
        
