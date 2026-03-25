# Implementation Plan: Raspberry Pi Music Player

Building a PySide6 music player for 320x240 display with MPD backend.

## User Review Required

> [!IMPORTANT]
> - MPD server is expected to be running. If not, I will implement a mock logic for development/demonstration.
> - The display size is strictly 320x240, which is very small. I will prioritize legibility and high contrast.
> - Current `./app/data` is missing; I will create a dummy directory for testing if needed.

## Proposed Changes

### Frontend Architecture: Composition over Inheritance

To ensure loose coupling and testability, the UI follows a **Composition-based** model where screens are built by combining reusable **UIHandlers**.

- **`BaseScreen`**: The foundational `QWidget` container for all screens. It delegates hardware/controller events (Up, Down, Select, etc.) to its attached handlers.
- **`UIHandler`**: A base class for encapsulating specific UI behaviors.
    - **`ListHandler`**: Manages `QListWidget` state, navigation (up/down), and selection. Used by `HomeScreen`, `AlbumListScreen`, `TrackListScreen`, etc.
    - **`PlaybackHandler`**: Manages playback metadata display and progress updates. Used by `NowPlayingScreen`.
- **`Navigator`**: Manages the lifecycle and transitions between `BaseScreen` instances.

### Backend: MPD Service
- **`mpd_service.py`**: A singleton-like service that provides a clean API for MPD interactions, shielding the UI from the raw `python-mpd2` library.

### Styling
- `style.qss`: Global stylesheet for a premium look on a small screen.

## Verification Plan

### Automated Tests
- Mock MPD server for testing client logic.
- Snapshot testing for screen layouts (if possible in the environment).

### Manual Verification
- Verify navigation via direction buttons (Up, Down, Left, Right, Select).
- Check 320x240 layout for usability.
