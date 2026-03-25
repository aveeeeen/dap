from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PySide6.QtCore import Qt
import styling

class AlbumItemWidget(QWidget):
    def __init__(self, mpd_service , parent=None):
        super().__init__(parent)
        self.mpd_service = mpd_service
        self.setObjectName("AlbumItemWidget")
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        album_item_layout = QHBoxLayout(self)
        album_item_layout.setAlignment(Qt.AlignCenter)
        album_item_layout.setContentsMargins(0, 0, 0, 0)
        album_item_layout.setSpacing(8)
        
        self.album_artwork = QLabel("no image")
        self.album_artwork.setFixedSize(40, 40)
        self.album_artwork.setAlignment(Qt.AlignCenter)
        
        self.album_metadata = QWidget()
        self.album_metadata.setAttribute(Qt.WA_TranslucentBackground)

        album_metadata_layout = QVBoxLayout(self.album_metadata)
        album_metadata_layout.setContentsMargins(0, 0, 0, 0)
        album_metadata_layout.setSpacing(0)
        
        self.album_title = QLabel("")
        self.album_title.setObjectName("AlbumTitle")
        self.album_title.setAlignment(Qt.AlignLeft)
        styling.set_style(self.album_title, styling.album_title_style(styling.dark))
        album_metadata_layout.addWidget(self.album_title, alignment=Qt.AlignLeft)
        
        self.album_artist = QLabel("")
        self.album_artist.setObjectName("AlbumArtist")
        self.album_artist.setAlignment(Qt.AlignLeft)
        styling.set_style(self.album_artist, styling.album_artist_style(styling.dark))
        album_metadata_layout.addWidget(self.album_artist, alignment=Qt.AlignLeft)
        
        album_item_layout.addWidget(self.album_artwork, alignment=Qt.AlignLeft)
        album_item_layout.addWidget(self.album_metadata, 1)
        

    def set_data(self, album_data):
        self.album_title.setText(album_data.get('album', 'Unknown'))
        self.album_artist.setText(album_data.get('albumartist', 'Unknown Artist'))
        
        # Fetch and display artwork
        artwork_data = self.mpd_service.get_artwork(album_data.get('file'))
        if artwork_data:
            from PySide6.QtGui import QPixmap
            pixmap = QPixmap()
            pixmap.loadFromData(artwork_data)
            self.album_artwork.setPixmap(pixmap.scaled(self.album_artwork.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.album_artwork.setText("")
        else:
            # self.album_artwork.setPixmap(QPixmap())
            self.album_artwork.setText("no image")