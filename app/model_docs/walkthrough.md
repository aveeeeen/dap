# Music Player Walkthrough

This project implements a PySide6-based music player for Raspberry Pi with a 320x240 display and MPD backend.

## Architecture

The system is divided into three main layers:
1. **Backend Service ([mpd_service.py](file:///usr/app/app/services/mpd_service.py))**: Handles all communication with the MPD server using `python-mpd2`. It uses PySide6 Signals to notify the UI of status/track updates.
2. **Navigation Controller ([navigator.py](file:///usr/app/app/ui/navigator.py))**: Manages a stack of screens, allowing for nested navigation (e.g., Artist -> Album -> Tracks).
3. **UI Screens (`app/ui/screens/`)**: Individual widgets for Home, Lists, and Now Playing views, optimized for 320x240 resolution.

## Project Structure

```text
/usr/app/
├── main.py                  # Entry point
├── controller_widget.py     # Bottom screen button UI
├── app/
│   ├── services/
│   │   └── mpd_service.py   # MPD client logic
│   ├── ui/
│   │   ├── navigator.py     # Screen stack management
│   │   └── screens/
│   │       ├── base.py      # Base screen and List screen
│   │       ├── home.py      # Main menu
│   │       ├── album_list.py
│   │       ├── artist_list.py
│   │       ├── track_list.py
│   │       └── now_playing.py # Playback view
├── app/data/                # Music files (mp3, flac)
└── mpd.conf                 # MPD server configuration
```

## Key Features

- **320x240 Optimized UI**: Large text and high-contrast elements for small screens.
- **Decoupled Logic**: UI components don't talk to MPD directly; they use the `MpdService`.
- **Physical Button Simulation**: The `ControllerWidget` replicates the physical buttons of a Raspberry Pi handheld device.

## How to Run

1. Ensure MPD is running with the provided `mpd.conf`:
   ```bash
   mpd ./mpd.conf
   ```
2. Run the application:
   ```bash
   ./env/bin/python main.py
   ```

## Navigation Controls

- **UP / DOWN**: Move selection in lists.
- **SELECT**: Enter menu item / Play track / Toggle Play-Pause in Now Playing.
- **BACK**: Return to the previous screen.
- **HOME**: Return to the main menu.
- **LEFT / RIGHT**: Previous / Next track (in Now Playing).
