from .base import BaseScreen
from ..components.list_handler import ListHandler

class ArtistListScreen(BaseScreen):
    def __init__(self, navigator, mpd_service):
        super().__init__("ARTISTS", navigator, mpd_service)
        self.list_handler = self.add_handler(ListHandler(self, mpd_service, self.handle_selection))
        self.load_artists()

    def load_artists(self):
        artists = self.mpd_service.get_artists()
        artists.sort(key=lambda x: x.get('artist', '').lower())
        self.list_handler.set_items(list(map(lambda x: x['artist'], artists)))

    def handle_selection(self, artist_name):
        from .album_list_by_artist import AlbumListByArtistScreen
        self.navigator.navigate_to(AlbumListByArtistScreen(self.navigator, self.mpd_service, artist_name))
