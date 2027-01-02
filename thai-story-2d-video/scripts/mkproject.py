"""script.json + weather.json -> project.json. {key} in the script becomes the number weather.json[key] in Thai words.
Run before narrate.py sample and again after it: scene lengths follow the real length of each spoken take."""
import json, os, re, math, sys
rd = lambda f: json.load(open(f, encoding='utf-8')); S = rd('script.json'); X = rd('weather.json')
DG = 'ศูนย์ หนึ่ง สอง สาม สี่ ห้า หก เจ็ด แปด เก้า'.split()
def words(v):
    s = str(v)
    if s[0] in '-−': return 'ลบ' + words(s[1:])
    a, _, b = s.partition('.'); n = int(a)
    if b and int(b): return words(n) + 'จุด' + ''.join(DG[int(c)] for c in b)
    if n >= 100: return DG[n // 100] + 'ร้อย' + (words(n % 100) if n % 100 != 1 else 'เอ็ด') * (n % 100 > 0)
    if n < 10: return DG[n]
    return {1: '', 2: 'ยี่'}.get(n // 10, DG[n // 10]) + 'สิบ' + ({0: '', 1: 'เอ็ด'}.get(n % 10, DG[n % 10]))
fill = lambda t: re.sub(r'\{(\w+)\}', lambda m: words(X[m[1]]), t)
P = {k: S[k] for k in ('voice', 'rate', 'pitch', 'takes', 'sentence_gap', 'word_shift', 'say_as', 'sfx_gain', 'fps') if k in S}
scenes = [dict(say=fill(s['say']), subs=fill(s['subs']), lead=s.get('lead', .35), cues=[], look='sunny') for s in S['scenes']]
json.dump(dict(P, duration=1, scenes=scenes), open('project.json', 'w', encoding='utf-8'), ensure_ascii=False)
sys.argv = ['narrate.py', 'path']; ns = {}; src = open('narrate.py', encoding='utf-8').read(); exec(src[:src.index("if sys.argv[1] == 'sample'")], ns)
t = 0
for sc, s in zip(scenes, S['scenes']):
    p = ns['take_path'](P['voice'], sc['say']) + '.json'; d = 9
    if os.path.exists(p): d = max(x[0] + x[1] for x in rd(p)) + .1 + sc['lead'] + s.get('tail', .4)
    sc['start'] = t; t = math.ceil((t + d) * 4) / 4; sc['end'] = t
fx = S.get('sfx') or [['birds', .2, 5, .045], ['ping', .25, 1174.7, .08, .5]] + [['whoosh', s['start'], .4] for s in scenes[1:]]
json.dump(dict(P, duration=t, music=[dict(m, to=t if m['to']<0 else m['to']) for m in S['music']], sfx=fx, scenes=scenes), open('project.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('length', t, 's', [(s['start'], s['end']) for s in scenes])
