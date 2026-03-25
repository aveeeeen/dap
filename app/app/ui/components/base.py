from PySide6.QtCore import QObject

class UIHandler(QObject):
    def __init__(self, parent_widget):
        super().__init__(parent_widget)
        self.parent = parent_widget

    def on_up(self): pass
    def on_down(self): pass
    def on_left(self): pass
    def on_right(self): pass
    def on_select(self): pass
