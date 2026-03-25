from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel, QProgressBar, QStackedWidget
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt, Slot
from .base import UIHandler
from math import floor
import styling
import app.utils.utils as utils

class PlaybackHandler(UIHandler):
    def __init__(self, parent_widget, mpd_service):
        super().__init__(parent_widget)
        self.mpd_service = mpd_service

        self.container = QWidget(parent_widget)
        self.container.setContentsMargins(0, 0, 0, 0)
        main_container_layout = QVBoxLayout(self.container)
        # styling.set_style(self.container, styling.playback_container_style(styling.dark))

        self.playbackdata_container = QWidget()
        playbackdata_layout = QHBoxLayout(self.playbackdata_container)
        playbackdata_layout.setSpacing(0)
        styling.set_style(self.playbackdata_container, styling.playback_data_style(styling.dark))

        # Artwork Placeholder
        self.artwork = QLabel("no image")
        self.artwork.setFixedSize(120, 120)
        self.artwork.setAlignment(Qt.AlignCenter)
        self.artwork.setObjectName("Artwork")
        # styling.set_style(self.artwork, styling.artwork_style(styling.dark))
        playbackdata_layout.addWidget(self.artwork, alignment=Qt.AlignLeft)

        self.metadata_container = QWidget()
        metadata_layout = QVBoxLayout(self.metadata_container)
        metadata_layout.setAlignment(Qt.AlignCenter)
        metadata_layout.setContentsMargins(0, 4, 0, 4)
        metadata_layout.setSpacing(0)

        self.title_label = QLabel("Not Playing")
        self.title_label.setObjectName("TrackTitle")
        self.title_label.setWordWrap(True)
        self.title_label.setAlignment(Qt.AlignLeft)
        styling.set_style(self.title_label, styling.track_title_style(styling.dark))
        metadata_layout.addWidget(self.title_label, alignment=Qt.AlignLeft)

        self.artist_label = QLabel("")
        self.artist_label.setObjectName("TrackArtist")
        self.artist_label.setAlignment(Qt.AlignLeft)
        styling.set_style(self.artist_label, styling.track_artist_style(styling.dark))
        metadata_layout.addWidget(self.artist_label, alignment=Qt.AlignLeft)

        playbackdata_layout.addWidget(self.metadata_container, 1)

        self.status_container = QWidget()
        status_layout = QVBoxLayout(self.status_container)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setAlignment(Qt.AlignCenter)
        status_layout.setSpacing(8)

        from .progress_bar import CustomProgressBar
        self.progress = CustomProgressBar()
        self.progress.setObjectName("ProgressBar")
        status_layout.addWidget(self.progress)

        self.playback_data_layout = QHBoxLayout()
        self.playback_data_layout.setContentsMargins(0, 0, 0, 0)
        self.playback_data_layout.setSpacing(8)

        self.time_label = QLabel("0:00 / 0:00")
        self.time_label.setObjectName("TimeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)
        styling.set_style(self.time_label, styling.time_label_style(styling.dark))
        self.playback_data_layout.addWidget(self.time_label, alignment=Qt.AlignLeft)

        # self.playback_status = QHBoxLayout()
        # self.playback_status.setObjectName("PlaybackStatus")
        # self.playback_status.setAlignment(Qt.AlignCenter)
        # styling.set_style(self.playback_status, styling.time_label_style(styling.dark))
        self.playback_mode = QStackedWidget()
        self.playback_mode.setFixedSize(16, 16)
        self.playback_mode.addWidget(utils.create_colorized_label("/usr/app/assets/icons/repeat.svg", styling.dark["text"]))
        self.playback_mode.addWidget(utils.create_colorized_label("/usr/app/assets/icons/shuffle.svg", styling.dark["text"]))
        self.playback_mode.addWidget(utils.create_colorized_label("/usr/app/assets/icons/move-right.svg", styling.dark["text"]))
        self.playback_mode.addWidget(QLabel("SNG"))
        self.playback_mode.addWidget(QLabel("OFF"))
        self.playback_mode.setCurrentIndex(4)
        self.playback_data_layout.addWidget(self.playback_mode, alignment=Qt.AlignRight)

        status_layout.addLayout(self.playback_data_layout)

        main_container_layout.addWidget(self.playbackdata_container)
        main_container_layout.addWidget(self.status_container)

        self.current_duration = 0.0
        self.mpd_service.status_updated.connect(self.update_ui)
        self.mpd_service.track_changed.connect(self.update_track)

    @Slot(dict)
    def update_ui(self, status):
        if not status: return
        
        elapsed = float(status.get("elapsed", 0))
        # Use status duration if available, otherwise fallback to stored duration
        duration = float(status.get("duration", self.current_duration))
        
        if duration > 0:
            self.progress.setRange(0, 1000)
            val = int((elapsed / duration) * 1000)
            self.progress.setValue(val)
        else:
            self.progress.setValue(0)
            
        self.time_label.setText(f"{self.format_time(elapsed)} / {self.format_time(duration)}")
        
        if status.get("repeat") == "1":
            self.playback_mode.setCurrentIndex(0)
        elif status.get("random") == "1":
            self.playback_mode.setCurrentIndex(1)
        elif status.get("consume") == "1":
            self.playback_mode.setCurrentIndex(2)
        elif status.get("single") == "1":
            self.playback_mode.setCurrentIndex(3)
        else:
            self.playback_mode.setCurrentIndex(4)

    @Slot(dict)
    def update_track(self, track):
        if not track: return
        file_path = track.get("file")
        self.current_duration = float(track.get("duration", 0))
        
        self.title_label.setText(track.get("title", file_path or "Unknown"))
        self.artist_label.setText(track.get("artist", "Unknown Artist"))

        # Fetch and display artwork
        artwork_data = self.mpd_service.get_artwork(file_path)
        if artwork_data:
            from PySide6.QtGui import QPixmap
            pixmap = QPixmap()
            pixmap.loadFromData(artwork_data)
            self.artwork.setPixmap(pixmap.scaled(self.artwork.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.artwork.setText("")
        else:
            self.artwork.setPixmap(QPixmap())
            self.artwork.setText("no image")

    def format_time(self, seconds):
        mins = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{mins}:{secs:02d}"

    def on_select(self):
        self.mpd_service.play_pause()

    def on_left(self):
        self.mpd_service.previous()

    def on_right(self):
        self.mpd_service.next()

    def widget(self):
        return self.container
