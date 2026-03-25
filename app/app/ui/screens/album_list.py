from .base import BaseScreen
from ..components.list_handler import ListHandler
from ..components.items.album_item_widget import AlbumItemWidget

class AlbumListScreen(BaseScreen):
    def __init__(self, navigator, mpd_service):
        super().__init__("ALBUMS", navigator, mpd_service)
        self.list_handler = self.add_handler(ListHandler(self, mpd_service, self.handle_selection, "album_item"))
        self.load_albums()

    def load_albums(self):
        albums: list[dict] = self.mpd_service.get_albums()
        albums.sort(key=lambda x: x.get('albumartist', '').lower())
        self.list_handler.set_items(albums, display_func=lambda a: f"{a.get('album', 'Unknown')}\n{a.get('albumartist', 'Unknown')}")

    def handle_selection(self, album_data):
        album_name = album_data.get('album')
        from .track_list import TrackListScreen
        self.navigator.navigate_to(TrackListScreen(self.navigator, self.mpd_service, album_name))
