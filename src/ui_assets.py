# Copies the native-size interface images from ../../ASSETS into src/ui/.
# Only run it again when those images change:  python3 src/ui_assets.py
import glob, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, '..', '..', 'ASSETS')
I = os.path.join(A, 'Interface pixel art')
def copy(files, dest):
    d = os.path.join(HERE, dest); os.makedirs(d, exist_ok=True)
    if dest.startswith('ui'):
        for f in glob.glob(os.path.join(d, '*.png')): os.remove(f)
    for f in files: shutil.copyfile(f, os.path.join(d, os.path.basename(f)))
    print(dest, len(files))
g = lambda p: sorted(glob.glob(os.path.join(I, p)))
ui = g('01 Fonds/1x/*.png') + [f for f in g('02 Orbes/1x/*.png') if 'violet' not in f] + g('03 Boutons/1x/*.png') \
   + g('04 Onglets/1x/onglet-*.png') + g('04 Onglets/1x/icone-pirater.png') + g('08 Objets/1x/*.png') \
   + [f for f in g('05 HUD/1x/*.png') if 'portrait' not in f and 'symbole' not in f and 'entete-ennemi' not in f] + g('05 HUD/1x/portrait-cube-test.png')
skip = ('esquive.png', 'esquive-planche-4.png', 'onglet-pirater-actif.png', 'onglet-vaisseau.png', 'onglet-vaisseau-actif.png', 'onglet-apparence.png')
copy([f for f in ui if os.path.basename(f) not in skip], 'ui')
copy([f for f in g('03 Boutons gaucher/1x/*.png') if os.path.basename(f) not in skip], 'ui_gau')
copy(g('02 Orbes/daltonien/1x/*.png'), 'ui_dal')
copy([f for f in g('06 Ecran skin/1x/*.png')], 'ui_skin')
# list order = unlock order: put the matching number (drawn top right) on each line
from PIL import Image
ORDER, DRAWN = 'orange rouge vert jaune bleu violet rose noir or'.split(), 'orange bleu vert noir rose rouge jaune violet or'.split()
for suf, box in (('', (79, 0, 98, 7)), ('-choisi', (101, 0, 120, 7)), ('-bloque', (101, 0, 120, 7))):
    src = {c: Image.open(os.path.join(I, '06 Ecran skin', '1x', f'skin-{c}{suf}.png')).convert('RGBA') for c in ORDER}
    for n, c in enumerate(ORDER):
        im = src[c].copy(); im.paste(src[DRAWN[n]].crop(box), box[:2])
        p = os.path.join(HERE, 'ui_skin', f'skin-{c}{suf}.png')
        if os.path.exists(p): im.save(p, optimize=True)
# sleep mode, shop and scrolling parts (01 Pod and 02 Scene: scene_assets.py)
v = lambda p: sorted(glob.glob(os.path.join(A, p)))
off = lambda f: 'desactive' in f and 'imprimer' not in f or 'icone-' in f or ('retour' in f or 'quitter' in f) and 'choisi' in f
copy([f for f in v('Mode veille/0[3-7]*/1x/*.png') + v('Mode veille - achats/*/1x/*.png') if not off(os.path.basename(f))], 'ui_vei')
for f in g('09 Ecran titre/1x/*.png'): shutil.copyfile(f, os.path.join(HERE, 'ui', os.path.basename(f)))
shutil.copyfile(os.path.join(A, 'Onglet pod', '1x', 'onglet-pod.png'), os.path.join(HERE, 'ui', 'onglet-pod.png'))
# animated title logo, instead of the first one
os.remove(os.path.join(HERE, 'ui', 'logo.png'))
for f in v('Logo titre glitch/1x/*.png'): shutil.copyfile(f, os.path.join(HERE, 'ui', os.path.basename(f)))
copy(g('07 Polices/*.ttf'), 'font')
copy(sorted(glob.glob(os.path.join(A, 'Ennemis retouches', '*.png'))), 'spr2')
copy(sorted(glob.glob(os.path.join(A, 'Ennemi cube-test', 'cube_test*.png'))), 'spr2')
# latest header and turn counter, on top of the first set
for n, f in (('Interface pixel art - coups ennemi', 'compteur-coups*.png'), ('Interface pixel art - faiblesse icone', 'entete-ennemi.png'), ('Interface pixel art - nom ennemi', 'nom-ennemi.png')):
    for p in glob.glob(os.path.join(A, n, '1x', f)): shutil.copyfile(p, os.path.join(HERE, 'ui', os.path.basename(p))); print(os.path.basename(p))
# modules of the enemies, unstable orb, missions
copy([f for f in v('Modules et missions/*/1x/*.png') if not os.path.basename(f)[:-4] in ('icone-missions', *(f'explosion-{i}' for i in range(1, 7)))], 'ui_mod')
# effects of the shots (pixelfx, MIT: ../LICENSE-pixelfx.txt) and of the Bio shot (our own drawing)
copy([os.path.join(A, 'Effets pixelfx', 'Planches 1x', f + '.png') for f in ('tir-plasma-planche-14', 'tir-cryo-lance-planche-4', 'tir-cryo-impact-planche-12', 'tir-ion-planche-14', 'contre-attaque-planche-9')] + v('Tir Bio/1x/*.png'), 'ui_tir')
# decks in layers (space, wall, lights, door, foreground), and the module icons with an outline for the dark ones
D = os.path.join(HERE, 'ui_pont'); os.makedirs(D, exist_ok=True)
for n in '123':
    for f in v(f'Salles eclairees/Jeu/pont-{n}/*.webp'): shutil.copyfile(f, os.path.join(D, n + '-' + os.path.basename(f)))
    shutil.copyfile(os.path.join(A, 'Salles eclairees/Jeu', 'pont-' + n, 'lumieres.json'), os.path.join(D, n + '.json'))
copy(v('Salles eclairees/Jeu/Icones module lisere/*.png'), 'ui_lis')
