import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QStackedWidget
from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtCore import Qt

# Add the current directory to sys.path to import our app package
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.mpd_service import MpdService
from app.ui.navigator import Navigator
from app.ui.screens.home import HomeScreen
import styling

class MusicPlayerWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Raspberry Pi Music Player")
        self.showFullScreen()

        # Initialize Services
        self.mpd_service = MpdService()
        if not self.mpd_service.connect_to_server():
            print("Warning: Could not connect to MPD server.")

        # Main Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Top Display Area (320x240)
        self.display_stack = QStackedWidget()
        self.display_stack.setFixedSize(320, 240)
        self.display_stack.setObjectName("DisplayStack")

        styling.set_style(self.display_stack, styling.main_style(styling.dark))
        
        # Navigator
        self.navigator = Navigator(self.display_stack)
        
        # Initial Screen
        home_screen = HomeScreen(self.navigator, self.mpd_service)
        self.navigator.navigate_to(home_screen)

        # Bottom Controller Area
        from controller_widget import ControllerWidget
        self.controller = ControllerWidget(self.on_controller_event)

        main_layout.addWidget(self.display_stack, 0, Qt.AlignCenter)
        main_layout.addStretch(1)
        main_layout.addWidget(self.controller, 0, Qt.AlignCenter)

    def on_controller_event(self, event_type):
        current_screen = self.navigator.current_screen()
        if not current_screen: return

        if event_type == "up":
            current_screen.on_up()
        elif event_type == "down":
            current_screen.on_down()
        elif event_type == "left":
            current_screen.on_left()
        elif event_type == "right":
            current_screen.on_right()
        elif event_type == "select":
            current_screen.on_select()
        elif event_type == "home":
            self.navigator.home()
        elif event_type == "back":
            self.navigator.back()
        elif event_type == "exit":
            print("exiting")
            self.mpd_service.kill()
            self.mpd_service.disconnect()
            QApplication.quit()
    
    # @Slot(str)
    # def set_theme(self, theme):
    #     styling.set_style(self.display_stack, styling.main_style(theme))

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Set font
    try:
        if os.path.exists("./assets/fonts/Zen_Kaku_Gothic_Antique/ZenKakuGothicAntique-Regular.ttf"):
           QFontDatabase.addApplicationFont("./assets/fonts/Zen_Kaku_Gothic_Antique/ZenKakuGothicAntique-Regular.ttf") 
    except Exception as e:
        print(f"Failed to load font: {e}")
    
    # Load Styling BEFORE creating the window
    try:
        if os.path.exists("style.qss"):
            with open("style.qss", "r") as f:
                app.setStyleSheet(f.read())
    except Exception as e:
        print(f"Failed to load stylesheet: {e}")

    window = MusicPlayerWindow()
    window.show()
    sys.exit(app.exec())
