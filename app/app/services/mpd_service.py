import time
from mpd import MPDClient, ConnectionError
from PySide6.QtCore import QObject, Signal, Slot, QTimer

class MpdService(QObject):
    connection_changed = Signal(bool)
    status_updated = Signal(dict)
    track_changed = Signal(dict)
    error_occurred = Signal(str)

    def __init__(self, host="localhost", port=6600):
        super().__init__()
        self.host = host
        self.port = port
        self.client = MPDClient()
        self.connected = False
        self.playback_status = {}
        
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_status)
        self.update_timer.setInterval(1000)

    def connect_to_server(self):
        try:
            self.client.connect(self.host, self.port)
            self.connected = True
            self.connection_changed.emit(True)
            self.update_timer.start()
            self.client.update()
            self.playback_status = self.client.status()
            return True
        except Exception as e:
            self.error_occurred.emit(f"Connection failed: {e}")
            return False

    def disconnect(self):
        try:
            print("dissconecting service")
            self.client.disconnect()
        except:
            print("dissconecting service failed")
            pass
        print("dissconnected")
        self.connected = False
        self.connection_changed.emit(False)
        self.update_timer.stop()

    def kill(self):
        print("shutting down mpd server")
        self.client.kill()

    @Slot()
    def update_status(self):
        if not self.connected:
            return
        try:
            status = self.client.status()
            self.playback_status = status
            self.status_updated.emit(status)
            
            song = self.client.currentsong()
            if song:
                self.track_changed.emit(song)
        except (ConnectionError, Exception) as e:
            self.connected = False
            self.connection_changed.emit(False)
            self.update_timer.stop()
            self.error_occurred.emit(f"Lost connection: {e}")

    def get_albums(self):
        if not self.connected: return []
        # list album group by albumartist
        albums = self.client.list("album", "group", "albumartist")
        for album in albums:
            album["file"] = self.client.find("album", album["album"])[0]["file"]
        print(albums)
        return albums

    def get_tracks(self, album):
        if not self.connected: return []
        return self.client.find("album", album)

    def get_artists(self):
        if not self.connected: return []
        return self.client.list("artist")

    def play_track(self, file_path):
        if not self.connected: return
        self.client.clear()
        self.client.add(file_path)
        self.client.play()

    def play_pause(self):
        if not self.connected: return
        status = self.client.status()
        if status.get("state") == "play":
            self.client.pause(1)
        else:
            self.client.play()
    
    def set_playback_mode(self, mode):
        if mode == "repeat":
            self.client.repeat(1)
        elif mode == "random":
            self.client.random(1)
        elif mode == "single":
            self.client.single(1)
        elif mode == "consume":
            self.client.consume(1)
    
    def load_current_playlist_play(self, file_paths):
        if not self.connected: return
        self.client.clear()
        for file_path in file_paths:
            self.client.add(file_path)
        self.client.play()

    def next(self):
        if not self.connected: return
        try:
            self.client.next()
        except:
            pass

    def previous(self):
        if not self.connected: return
        try:
            self.playback_status = self.client.status()
            if float(self.playback_status.get("elapsed", 0)) > 2:
                self.client.seekcur(0)
            else:
                self.client.previous()
        except:
            pass
    
    def seek(self, seconds):
        if not self.connected: return
        status = self.client.status()
        if "elapsed" in status:
            new_pos = max(0, float(status["elapsed"]) + seconds)
            self.client.seekcur(new_pos)

    def get_artwork(self, file_path):
        """Fetch artwork (binary data) for a given file path."""
        if not self.connected or not file_path: return None
        
        # Try readpicture (embedded) first, then albumart (folder.jpg etc)
        for cmd in [self.client.readpicture, self.client.albumart]:
            try:
                ret = cmd(file_path)
                if ret and "binary" in ret:
                    return ret["binary"]
            except:
                continue
        return None
