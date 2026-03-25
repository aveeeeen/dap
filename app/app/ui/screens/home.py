from .base import BaseScreen
from ..components.list_handler import ListHandler

class HomeScreen(BaseScreen):
    def __init__(self, navigator, mpd_service):
        super().__init__("HOME", navigator, mpd_service)
        self.list_handler = self.add_handler(ListHandler(self, mpd_service, self.handle_selection))
        self.list_handler.set_items(["ALBUM", "ARTIST", "SETTINGS", "NOW PLAYING"])

    def handle_selection(self, text):
        if text == "ALBUM":
            from .album_list import AlbumListScreen
            self.navigator.navigate_to(AlbumListScreen(self.navigator, self.mpd_service))
        elif text == "ARTIST":
            from .artist_list import ArtistListScreen
            self.navigator.navigate_to(ArtistListScreen(self.navigator, self.mpd_service))
        elif text == "SETTINGS":
            from .settings import SettingsScreen
            self.navigator.navigate_to(SettingsScreen(self.navigator, self.mpd_service))
        elif text == "NOW PLAYING":
            from .now_playing import NowPlayingScreen
            self.navigator.navigate_to(NowPlayingScreen(self.navigator, self.mpd_service))
