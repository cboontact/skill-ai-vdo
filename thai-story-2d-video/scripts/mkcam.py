import re
s=open('sc_a.js',encoding='utf-8').read().split('const S=[')[1]+open('sc_b.js',encoding='utf-8').read()
o=[]
for blk in re.split(r'\n// \d+ ',s)[1:]:
    n=len(o)+1; V=dict(re.findall(r"(\w+)=at\(\d+,'([^']+)'\)",blk)); C=['[0, 0, 540, 920, 1.055]']
    for i,(d,k) in enumerate(re.findall(r'^ \[(\w+)-\.(\d+),u=>',blk,re.M)): C.append(f'["{V[d]}", -0.{k}, {[540,555,525][(i+n)%3]}, {[980,940,960][(i*2+n)%3]}, {[1.05,1.07,1.06][(i+n)%3]}]')
    H=[f'["{V[v]}", 0, {[18,26][j]}]' for j,v in enumerate([v for v in re.findall(r"LB\('[^']+',t,(\w)[,+]",blk) if v in V][:2])]
    o.append(f'MV({n},[{", ".join(C)}],[{", ".join(H)}]),')
c=open('cam.js',encoding='utf-8').read(); i=c.index('const CAM=['); j=c.index('\n];',i) if '\n];' in c[i:] else len(c)
c=c[:i]+'const CAM=[\n'+'\n'.join(o)+'\n];\n'
c=re.sub(r"const TINTS=\[.*?\];","const TINTS=['235,205,255','255,225,190','225,250,215','255,225,170','255,215,235','210,220,255','255,195,205','225,225,255','255,220,235','215,235,255','255,215,190','255,225,185','215,230,255','215,245,235','210,215,255','255,240,190','215,210,255','255,225,205','225,240,255'];",c,flags=re.S)
c=re.sub(r"const TR=\[.*?\];","const TR=['portal','eye','zoom','slash','portal','lift','zoom','strips','eye','whip','slash','lift','whip','strips','eye','zoom','slash','lift','portal'];",c,flags=re.S)
open('cam.js','w',encoding='utf-8').write(c); print(len(o))
