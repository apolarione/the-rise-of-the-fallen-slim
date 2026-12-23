# Converts the robot GIFs (../../Robot <couleur>/pod-<couleur>-<anim>-64.gif)
# into one sprite sheet per colour: spr2/robot_<couleur>.webp
# Rows: 0 pose, 1 attaque, 2 degats, 3 rafales, 4 tir-charge, 5 scan (every
# other frame), 6 esquive, 7 defense, 8 esquive-droite (64x64 frames).
# Needs Pillow. Only run it again when the robot GIFs change:
#   python3 src/robot_sheets.py
import json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..')
ANIMS = ['pose', 'attaque', 'degats', 'rafales', 'tir-charge', 'scan', 'esquive', 'defense', 'esquive-droite']
COLORS = ['orange', 'bleu', 'vert', 'noir', 'rose', 'rouge', 'jaune', 'violet', 'or']
FILE = {'orange': 'ivoire-bleu'}  # colour name used in the GIF files
DIR = {'or': 'ASSETS/Robot or'}

def frames(path):
    im = Image.open(path)
    out = []
    for i in range(im.n_frames):
        im.seek(i)
        out.append((im.convert('RGBA'), im.info.get('duration', 100)))
    return out

timings = None
for c in COLORS:
    rows = [frames(os.path.join(SRC, 'ASSETS/Esquive droite' if a == 'esquive-droite' else DIR.get(c, f'Robot {c}'), f'pod-{FILE.get(c, c)}-{a}-64.gif')) for a in ANIMS]
    i = ANIMS.index('scan')
    rows[i] = [(f, 2 * d) for f, d in rows[i][::2]]
    cols = max(len(r) for r in rows)
    sheet = Image.new('RGBA', (cols * 64, len(rows) * 64))
    for y, r in enumerate(rows):
        for x, (f, _) in enumerate(r):
            sheet.paste(f, (x * 64, y * 64))
    sheet.save(os.path.join(HERE, 'spr2', f'robot_{c}.webp'), lossless=True, quality=100, method=6)
    t = [[d for _, d in r] for r in rows]
    assert timings is None or timings == t, 'timings differ between colours'
    timings = t
print('ROBOT_D=' + json.dumps(timings, separators=(',', ':')))
