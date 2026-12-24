# Makes the airlock door and the Boss 01 sheets (ui_dec/*.webp) from ../../Decors, ../../Boss
# and ../../ASSETS/Mode veille.
# Only run it again when those images change:  python3 src/scene_assets.py
import glob, os
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, '..', '..')
OUT = os.path.join(HERE, 'ui_dec'); os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, '*')): os.remove(f)
LZ, NODITHER = Image.Resampling.LANCZOS, Image.Dither.NONE
total = 0

def save(im, name):
    global total
    p = os.path.join(OUT, name + '.webp'); im.save(p, lossless=True, quality=100, method=6, exact=False)
    total += os.path.getsize(p); print(name, im.size, os.path.getsize(p))

def load(path, pick, fix):
    im = Image.open(os.path.join(R, path)); out = []
    for k in pick(im.n_frames) if callable(pick) else pick:
        im.seek(k); out.append(fix(im))
    return out

def grid(frames, cols):
    w, h = frames[0].size
    s = Image.new(frames[0].mode, (w * cols, h * -(-len(frames) // cols)))
    for i, f in enumerate(frames): s.paste(f, (i % cols * w, i // cols * h))
    return s

# --- decks: 1102 x 125, same height as decor-sas
W, H = 1102, 125
deck = lambda im: im.convert('RGB').resize((W, H), LZ)
OPEN = [2, 5, 8, 10, 12, 14, 16, 19, 23]   # one way; the game plays them backwards to close
DOOR1 = (515, 27, 588, 90)
D1 = 'Decors/Etage 01/vaisseau-porte-coulissante-jeu.gif'
# the decks themselves come in layers from ASSETS/Salles eclairees (ui_assets.py); the first picture of deck 1 only gives the airlock door
fr = load(D1, lambda N: [0] + OPEN, deck)
sheet = Image.new('RGB', (W, H + 63)); sheet.paste(fr[0], (0, 0)); sheet.paste(grid([f.crop(DOOR1) for f in fr[1:]], 9), (0, H))
pal = sheet.quantize(48, dither=NODITHER).convert('RGB')
open1, shut1 = pal.crop((0, H, 73 * 9, H + 63)), pal.crop(DOOR1)
# airlock (tutorial): the moving part of door 1 on top of its own door
sas = Image.open(os.path.join(HERE, 'ui', 'decor-sas.png')).convert('RGB'); sd = []
SX, SY = 188 - 36, 27
for i in range(9):
    f = open1.crop((73 * i, 0, 73 * i + 73, 63)); m = ImageChops.difference(f, shut1).convert('L').point(lambda v: 255 if v > 10 else 0)
    b = sas.crop((SX, SY, SX + 73, SY + 63)); b.paste(f, (0, 0), m); sd.append(b)
save(grid(sd, 9), 'porte-sas')

# --- Boss 01, quarter size
def cut(im):
    im = im.convert('RGBA'); im = im.resize((im.width // 4, im.height // 4), LZ)
    im.putalpha(im.getchannel('A').point(lambda v: 255 if v > 127 else 0)); return im
def boss(name, path, pick, cols=48, row=10):
    s = grid(load('Boss/Boss 01/' + path, pick, cut), row); a = s.getchannel('A')
    q = s.convert('RGB').quantize(cols, dither=NODITHER).convert('RGB').convert('RGBA'); q.putalpha(a)
    clear = Image.new('RGBA', s.size); clear.paste(q, (0, 0), a); save(clear, name)
every = lambda a, b, s: list(range(a, b, s))
boss('boss-1-pose', 'Phase 1/boss-01-phase-1-pose-v4.gif', every(0, 56, 2))
boss('boss-1-agitation', 'Phase 1/boss-01-phase-1-agitation-v2.gif', every(0, 56, 2))
boss('boss-transition', 'Transition/boss-01-atterrissage-phase-2.gif', every(26, 164, 2))
boss('boss-2-pose', 'Phase 2/boss-01-phase-2-pose-v2.gif', every(0, 100, 4))
boss('boss-2-attaque', 'Phase 2/boss-01-phase-2-attaque.gif', every(6, 46, 2))
boss('boss-2-degats', 'Phase 2/boss-01-phase-2-degats.gif', every(1, 24, 2))
boss('boss-2-gros-coup', 'Phase 2/boss-01-phase-2-gros-coup.gif', every(1, 41, 2))
boss('boss-2-mort', 'Phase 2/boss-01-phase-2-mort.gif', every(0, 108, 3))

# phase 1: cracks (under 66 and 33 % of life), hit and end, same framing as the pose
def sheet(name, n, out, count=None, level=127, folder='ASSETS/Boss 01 phase 1/boss-01-phase-1-', cols=48):
    ims = [Image.open(os.path.join(R, folder + f + '.png')).convert('RGBA') for f in name]
    fr = [im.crop((i * 300, 0, i * 300 + 300, 432)) for im in ims for i in range(n)][:count]
    out_fr = []
    for f in fr:
        f = f.resize((75, 108), LZ); f.putalpha(f.getchannel('A').point(lambda v: 255 if v > level else 0)); out_fr.append(f)
    s = grid(out_fr, 10); al = s.getchannel('A'); q = s.convert('RGB').quantize(cols, dither=NODITHER).convert('RGB').convert('RGBA')
    c = Image.new('RGBA', s.size); c.paste(q, (0, 0), al); save(c, out)
sheet(['degats-planche-4'], 4, 'boss-1-degats')
sheet(['mort-planche-19'], 19, 'boss-1-mort', 17)
sheet(['fissures-1', 'fissures-2'], 1, 'boss-1-fissures', level=70)

# --- sleep mode: Pod falls asleep (8 images) then wakes up (7), one strip per skin
V = 'ASSETS/Mode veille/01 Pod/pod-%s-%s-64.gif'
for c in 'orange rouge vert jaune bleu violet rose noir or'.split():
    n = 'ivoire-bleu' if c == 'orange' else c
    save(grid([f for k in ('endormissement', 'reveil') for f in load(V % (n, k), lambda N: range(N), lambda im: im.convert('RGBA'))], 15), 'veille-' + c)
L = Image.new('RGB', (1080, 111)); S2 = os.path.join(R, 'ASSETS/Mode veille/02 Scene/1x/')
L.paste(Image.open(S2 + 'lumiere-planche-4.png').convert('RGB'), (0, 0)); L.paste(Image.open(S2 + 'scene-veille.png').convert('RGB'), (864, 0))
save(L, 'veille-lumiere')
print('total', total)
