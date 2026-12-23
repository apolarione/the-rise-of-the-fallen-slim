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
skip = ('esquive.png', 'esquive-planche-4.png', 'onglet-pirater-actif.png', 'onglet-vaisseau-actif.png', 'onglet-apparence.png')
copy([f for f in ui if os.path.basename(f) not in skip], 'ui')
copy([f for f in g('03 Boutons gaucher/1x/*.png') if os.path.basename(f) not in skip], 'ui_gau')
copy(g('02 Orbes/daltonien/1x/*.png'), 'ui_dal')
copy([f for f in g('06 Ecran skin/1x/*.png') if 'robot-orange' not in f and 'orange-bloque' not in f], 'ui_skin')
copy(g('07 Polices/*.ttf'), 'font')
copy(sorted(glob.glob(os.path.join(A, 'Ennemis retouches', '*.png'))), 'spr2')
copy(sorted(glob.glob(os.path.join(A, 'Ennemi cube-test', 'cube_test*.png'))), 'spr2')
# latest header and turn counter, on top of the first set
for n, f in (('Interface pixel art - coups ennemi', 'compteur-coups*.png'), ('Interface pixel art - faiblesse icone', 'entete-ennemi.png'), ('Interface pixel art - nom ennemi', 'nom-ennemi.png')):
    for p in glob.glob(os.path.join(A, n, '1x', f)): shutil.copyfile(p, os.path.join(HERE, 'ui', os.path.basename(p))); print(os.path.basename(p))
