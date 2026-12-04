#!/usr/bin/env python3
"""Bundle the game into ONE HTML file for portals that only accept a single .html.
  build_single.py <out.html>               everything inlined (~13 MB, works offline)
  build_single.py <out.html> --cdn <base>  small file; images/sound/languages load from <base>
                                           e.g. https://cdn.jsdelivr.net/gh/<owner>/<repo>@<commit>/paint-bomb/"""
import base64, json, os, sys
GAME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
cdn = sys.argv[sys.argv.index('--cdn') + 1] if '--cdn' in sys.argv else None
mime = {'.webp': 'image/webp', '.mp3': 'audio/mpeg', '.json': 'application/json', '.png': 'image/png'}
amap = {}
for root, _, files in os.walk(os.path.join(GAME, 'assets')):
    for f in files:
        ext = os.path.splitext(f)[1]
        if ext not in mime: continue
        p = os.path.join(root, f); rel = os.path.relpath(p, GAME).replace(os.sep, '/')
        amap[rel] = 'data:%s;base64,%s' % (mime[ext], base64.b64encode(open(p, 'rb').read()).decode())
s = open(os.path.join(GAME, 'index.html'), encoding='utf-8').read()
def rep(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)
rep("im.src = 'assets/' + n + '.webp';", "im.crossOrigin = 'anonymous'; im.src = __a('assets/' + n + '.webp');")
rep('<img src="assets/w_${di.weapon}.webp"', '<img src="${__a(`assets/w_${di.weapon}.webp`)}"')
rep('<img src="assets/w_${w}.webp"', '<img src="${__a(`assets/w_${w}.webp`)}"')
for k in ('boss_goo', 'boss_rest', 'player'):
    rep('src="assets/%s.webp"' % k, 'src="%s"' % (cdn + 'assets/%s.webp' % k if cdn else amap['assets/%s.webp' % k]))
if cdn:
    amap = {}
    resolve = 'window.__a=function(p){return typeof p==="string"&&p.indexOf("assets/")===0?%s+p:p};' % json.dumps(cdn)
else:
    resolve = 'window.__A=%s;window.__a=function(p){return window.__A[p]||p};' % json.dumps(amap)
boot = ('<script>window.PBR_STANDALONE=true;' + resolve +
        '(function(f){window.fetch=function(u,o){return f(window.__a(u),o)}})(window.fetch.bind(window));'
        '</script>')
rep('<head>', '<head>\n' + boot)
open(out, 'w', encoding='utf-8').write(s)
print('wrote', out, round(os.path.getsize(out) / 1048576, 1), 'MB,', len(amap), 'assets inlined')
