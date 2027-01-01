#!/usr/bin/env python3
"""Build the standalone web version of Paint Bomb Rush (itch.io, own website, Android app).

    python3 paint-bomb/tools/build_web.py <output-dir>

Output: index.html (standalone mode: browser saves, no claude.ai ranking), assets/,
manifest.webmanifest, sw.js (offline cache), icons. The same folder is the Android app's web content.
"""
import json, os, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.dirname(HERE)
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(GAME, 'dist'))
VERSION = sys.argv[2] if len(sys.argv) > 2 else '1.0.0'

if os.path.exists(out): shutil.rmtree(out)
os.makedirs(out)
shutil.copytree(os.path.join(GAME, 'assets'), os.path.join(out, 'assets'))

html = open(os.path.join(GAME, 'index.html'), encoding='utf-8').read()
head = '''<meta name="description" content="Mix paint to match the target color and splat the charging slime monsters! 13 weapons, 12 monsters, 4 bosses, endless mode, achievements, skins, daily challenges, 50 languages.">
<meta name="theme-color" content="#14131c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta property="og:title" content="Paint Bomb Rush">
<meta property="og:description" content="Red + Yellow = Orange! Mix paint and splat the slime horde in the target color.">
<meta property="og:image" content="cover.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-192.png">
<script>window.PBR_STANDALONE = true;</script>
'''
assert '<title>Paint Bomb Rush</title>' in html
html = html.replace('<title>Paint Bomb Rush</title>', '<title>Paint Bomb Rush</title>\n' + head, 1)
sw_reg = '''<script>
if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => {});
</script>
</body>'''
html = html.replace('</body>', sw_reg, 1)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)

# icons: the paint gun on the game's dark tile (512 also used for the store listing)
icon_src = Image.open(os.path.join(GAME, 'assets', 'w_pistol.webp')).convert('RGBA')
for size in (192, 512):
    tile = Image.new('RGBA', (size, size), (20, 19, 28, 255))
    g = icon_src.resize((int(size * .84),) * 2, Image.LANCZOS)
    tile.alpha_composite(g, ((size - g.width) // 2, (size - g.height) // 2))
    tile.save(os.path.join(out, f'icon-{size}.png'))
    # maskable: keep the art inside the 80% safe zone
    m = Image.new('RGBA', (size, size), (20, 19, 28, 255))
    g = icon_src.resize((int(size * .66),) * 2, Image.LANCZOS)
    m.alpha_composite(g, ((size - g.width) // 2, (size - g.height) // 2))
    m.save(os.path.join(out, f'icon-maskable-{size}.png'))
cover = os.path.join(GAME, 'store', 'cover.png')
if os.path.exists(cover): shutil.copy(cover, os.path.join(out, 'cover.png'))
priv = os.path.join(GAME, 'store', 'privacy-policy.html')
if os.path.exists(priv): shutil.copy(priv, os.path.join(out, 'privacy-policy.html'))

json.dump({
    'name': 'Paint Bomb Rush', 'short_name': 'Paint Bomb', 'start_url': './index.html', 'scope': './',
    'display': 'fullscreen', 'orientation': 'portrait', 'background_color': '#14131c', 'theme_color': '#14131c',
    'description': 'Mix paint to match the target color and splat the charging slime monsters!',
    'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
              {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
              {'src': 'icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
}, open(os.path.join(out, 'manifest.webmanifest'), 'w'), indent=1)

files = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png']
for root, _, names in os.walk(os.path.join(out, 'assets')):
    for n in names: files.append(os.path.relpath(os.path.join(root, n), out).replace(os.sep, '/'))
open(os.path.join(out, 'sw.js'), 'w').write(f'''// Offline cache for Paint Bomb Rush {VERSION}
const CACHE = 'pbr-{VERSION}';
const FILES = {json.dumps(sorted(files))};
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request, {{ ignoreSearch: true }}).then(r => r || fetch(e.request)));
}});
''')
total = sum(os.path.getsize(os.path.join(r, n)) for r, _, ns in os.walk(out) for n in ns)
print(f'built {out}  ({len(files)} cached files, {total / 1e6:.1f} MB)')
