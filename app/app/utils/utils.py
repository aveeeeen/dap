from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap, QPainter, QColor
from PySide6.QtCore import QByteArray, QSize, QRect
from PySide6.QtWidgets import QLabel
from PySide6.QtSvg import QSvgRenderer

def create_colorized_label(svg_file_path, color_hex, size=None):
    renderer = QSvgRenderer(svg_file_path)
    if not renderer.isValid():
        return QLabel("Invalid SVG")
        
    if size is None:
        size = renderer.defaultSize()
    
    # Create a pixmap for the SVG
    pixmap = QPixmap(size)
    pixmap.fill(Qt.transparent)
    
    painter = QPainter(pixmap)
    # Render the SVG onto the pixmap first
    renderer.render(painter)
    
    # Now use SourceIn composition mode to fill the rendered shape with the target color
    painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
    painter.fillRect(pixmap.rect(), QColor(color_hex))
    painter.end()

    label = QLabel()
    label.setPixmap(pixmap)
    label.setScaledContents(True)
    return label
