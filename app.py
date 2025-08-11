import os
import json

from flask import Flask, render_template, abort

app = Flask(__name__)

# Directory containing JSON analysis files
DATA_DIR = app.root_path


def _parse_time(tstr):
    """Convert a HH:MM:SS timestamp into seconds."""
    h, m, s = tstr.split(':')
    return int(h) * 3600 + int(m) * 60 + int(s)


@app.route('/')
def index():
    """List available videos based on JSON files in the data directory."""
    try:
        files = sorted(f[:-5] for f in os.listdir(DATA_DIR) if f.endswith('.json'))
    except FileNotFoundError:
        files = []
    return render_template('index.html', video_ids=files)


@app.route('/video/<video_id>')
def video(video_id):
    """Render a page showing the video and its advertisement markers."""
    json_path = os.path.join(DATA_DIR, f'{video_id}.json')
    if not os.path.isfile(json_path):
        abort(404)
    with open(json_path, encoding='utf-8') as f:
        scenes = json.load(f)
    # determine video length from the last end_time
    video_length = 0
    for scene in scenes:
        sec = _parse_time(scene.get('end_time', '00:00:00'))
        if sec > video_length:
            video_length = sec
    return render_template(
        'video.html',
        video_id=video_id,
        scenes=scenes,
        video_length=video_length,
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
