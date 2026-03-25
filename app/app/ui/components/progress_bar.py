from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor, QBrush, QPen
from PySide6.QtCore import Qt
import styling

class CustomProgressBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.minimum = 0
        self.maximum = 1000
        self.value = 0
        self.fill_color = QColor(styling.dark['accent'])
        self.bg_color = QColor(styling.dark['text'])
        self.setFixedHeight(8)
        self.setFixedWidth(320 * 0.8)

    def setRange(self, min_val, max_val):
        self.minimum = min_val
        self.maximum = max_val
        self.update()

    def setValue(self, val):
        if val < self.minimum: val = self.minimum
        if val > self.maximum: val = self.maximum
        if self.value != val:
            self.value = val
            self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw background
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(self.bg_color))
        painter.drawRoundedRect(0, 0, self.width(), self.height(), 5, 5)

        # Draw fill
        if self.maximum > self.minimum:
            progress = (self.value - self.minimum) / (self.maximum - self.minimum)
            fill_width = int(self.width() * progress)
            if fill_width > 0:
                painter.setBrush(QBrush(self.fill_color))
                painter.drawRoundedRect(0, 0, fill_width, self.height(), 5, 5)
