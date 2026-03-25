from .base import BaseScreen
from ..components.list_handler import ListHandler

class AlbumListByArtistScreen(BaseScreen):
    def __init__(self, navigator, mpd_service, artist_name):
        super().__init__(f"ALBUMS: {artist_name}", navigator, mpd_service)
        self.artist_name = artist_name
        self.list_handler = self.add_handler(ListHandler(self, mpd_service, self.handle_selection, "album_item"))
        self.load_albums()

    def load_albums(self):
        songs = self.mpd_service.client.find("albumartist", self.artist_name)
        albums = self.mpd_service.get_albums()
        albums = [a for a in albums if a.get("albumartist") == self.artist_name]
        albums.sort(key=lambda x: x.get('album', '').lower())
        self.list_handler.set_items(albums)

    def handle_selection(self, album_data):
        album_name = album_data.get('album')
        from .track_list import TrackListScreen
        self.navigator.navigate_to(TrackListScreen(self.navigator, self.mpd_service, album_name))
