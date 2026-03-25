from .base import BaseScreen
from ..components.list_handler import ListHandler

class SettingsScreen(BaseScreen):
    def __init__(self, navigator, mpd_service):
        super().__init__("SETTINGS", navigator, mpd_service)
        self.list_handler = self.add_handler(ListHandler(self, mpd_service, self.handle_selection))
        self.list_handler.set_items(["Theme: Dark", "Theme: Light", "About"])

    def handle_selection(self, text):
        if text == "Theme: Dark":
            self.navigator.set_theme("dark")
        elif text == "Theme: Light":
            self.navigator.set_theme("light")
        elif text == "About":
            print("About")
