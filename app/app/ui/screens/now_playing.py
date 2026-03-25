from .base import BaseScreen
from ..components.playback_handler import PlaybackHandler

class NowPlayingScreen(BaseScreen):
    def __init__(self, navigator, mpd_service):
        super().__init__("NOW PLAYING", navigator, mpd_service)
        self.playback_handler = self.add_handler(PlaybackHandler(self, self.mpd_service))
        
        # Initial status update
        self.playback_handler.update_ui(self.mpd_service.client.status())
        self.playback_handler.update_track(self.mpd_service.client.currentsong())
