import os
from .base import BaseScreen
from ..components.list_handler import ListHandler

class TrackListScreen(BaseScreen):
    def __init__(self, navigator, mpd_service, album_name):
        super().__init__(f"TRACKS: {album_name}", navigator, mpd_service)
        self.album_name = album_name
        self.list_handler = self.add_handler(ListHandler(self, mpd_service, self.handle_selection))
        self.tracks = self.load_tracks()

    def load_tracks(self):
        tracks = self.mpd_service.get_tracks(self.album_name)
        tracks.sort(key=lambda x: int(x.get('track', '0').split('/')[0]))
        
        def display_format(track):
            title = track.get('title') or track.get('name') or os.path.basename(track.get('file', 'Unknown'))
            track_no = track.get('track', '').split('/')[0]
            return f"{track_no}. {title}" if track_no else title

        self.list_handler.set_items(tracks, display_func=display_format)
        return tracks

    def handle_selection(self, track_data):
        # find index of track_data in self.tracks
        selected_index = self.tracks.index(track_data)
        
        self.mpd_service.set_playback_mode("repeat")

        playlistList = []
        for i in range(selected_index, len(self.tracks)):
            playlistList.append(self.tracks[i].get('file'))
        for i in range(0, selected_index):
            playlistList.append(self.tracks[i].get('file'))
        
        self.mpd_service.load_current_playlist_play(playlistList)
        from .now_playing import NowPlayingScreen
        self.navigator.navigate_to(NowPlayingScreen(self.navigator, self.mpd_service))
