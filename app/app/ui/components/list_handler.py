from PySide6.QtWidgets import QListWidget, QListWidgetItem
from PySide6.QtCore import Qt
from .base import UIHandler
from .items.album_item_widget import AlbumItemWidget
import styling

class ListHandler(UIHandler):
    def __init__(self, parent_widget, mpd_service, on_selection_callback, item_widget: "album_item" or None = None):
        super().__init__(parent_widget)
        self.mpd_service = mpd_service
        self.list_widget = QListWidget(parent_widget)
        styling.set_style(self.list_widget, styling.list_style(styling.dark))
        self.list_widget.setObjectName("ListWidget")
        self.list_widget.verticalScrollBar().setObjectName("ScrollBar")
        styling.set_style(self.list_widget.verticalScrollBar(), styling.scrollbar_style(styling.dark))
        self.on_selection = on_selection_callback
        self.item_widget = item_widget if item_widget else None

    def set_items(self, items, display_func=None):
        self.list_widget.clear()
        if self.item_widget == "album_item":
            for item_data in items:
                item_widget = AlbumItemWidget(self.mpd_service)
                item_widget.set_data(item_data)
                item = QListWidgetItem(self.list_widget)
                item.setData(1000, item_data)
                from PySide6.QtCore import QSize
                hint = item_widget.sizeHint()
                # QListWidget::item has 12px padding and 4px margin = 32px total vertical/horizontal decorations
                item.setSizeHint(QSize(hint.width() + 32, hint.height() + 32))
                self.list_widget.addItem(item)
                self.list_widget.setItemWidget(item, item_widget)

        else:
            for item_data in items:
                text = display_func(item_data) if display_func else str(item_data)
                item = QListWidgetItem(text)
                item.setData(1000, item_data) # Use a high number for custom data to avoid conflicts
                self.list_widget.addItem(item)
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)

    def on_up(self):
        curr = self.list_widget.currentRow()
        if curr > 0:
            self.list_widget.setCurrentRow(curr - 1)

    def on_down(self):
        curr = self.list_widget.currentRow()
        if curr < self.list_widget.count() - 1:
            self.list_widget.setCurrentRow(curr + 1)

    def on_select(self):
        item = self.list_widget.currentItem()
        if item:
            self.on_selection(item.data(1000))
            
    def widget(self):
        return self.list_widget

