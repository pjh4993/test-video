# YouTube Advertisement Marker Visualization

This simple Flask application visualizes advertisement markers for YouTube videos based on precomputed JSON analysis files.

## Prerequisites

- Python 3.7 or higher
- Pip

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. Ensure your JSON files (named `<video_id>.json`) are present in the application root directory.
2. Run the application:
   ```bash
   python app.py
   ```
3. Open your browser at `http://localhost:5000`.

## Functionality

- **/** - Lists all available videos (detected by `.json` files).
- **/video/&lt;video_id&gt;** - Displays the embedded YouTube player and a timeline showing scenes with recommended ad insertion markers.

The timeline visualizes each scene as a green segment, and a red line marks the recommended ad insertion point (the scene midpoint), with tooltips showing timestamps and confidence scores.
Clicking on a green segment will seek the video to that scene's start time and display detailed information (all JSON fields) in a table below the timeline.
