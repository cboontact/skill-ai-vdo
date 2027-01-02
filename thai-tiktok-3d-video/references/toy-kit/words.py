"""words.py   the spoken words of every scene with their indexes and times, for SHOW.captions and for timing poses, words and effects"""
import json
W=json.load(open('vo/words.json',encoding='utf-8'))
for s in sorted({w[0] for w in W}): print(s,'  '.join(f'{i}:{w[3]}@{w[1]:.2f}' for i,w in enumerate([w for w in W if w[0]==s])))
