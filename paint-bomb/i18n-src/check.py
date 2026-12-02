# Validate a translation file against en.json: same keys, same {placeholders}, same <b> tag count.
import json, re, sys
en = json.load(open('/home/user/gold-price/paint-bomb/i18n-src/en.json'))
bad = 0
for path in sys.argv[1:]:
    try: tr = json.load(open(path))
    except Exception as e: print(path, 'INVALID JSON', e); bad += 1; continue
    miss = set(en) - set(tr); extra = set(tr) - set(en)
    probs = [f'missing {sorted(miss)[:5]}'] if miss else []
    if extra: probs.append(f'extra {sorted(extra)[:5]}')
    for k, v in en.items():
        if k not in tr: continue
        if not isinstance(tr[k], str) or not tr[k].strip(): probs.append(f'{k}: empty'); continue
        if sorted(re.findall(r'\{\w+\}', v)) != sorted(re.findall(r'\{\w+\}', tr[k])): probs.append(f'{k}: placeholders {re.findall(r"{\w+}", tr[k])}')
        if v.count('<b>') != tr[k].count('<b>') or v.count('</b>') != tr[k].count('</b>'): probs.append(f'{k}: <b> tags')
    print(path.split('/')[-1], 'OK' if not probs else 'PROBLEMS: ' + '; '.join(probs[:6])); bad += bool(probs)
sys.exit(1 if bad else 0)
