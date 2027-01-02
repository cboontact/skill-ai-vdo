# mgain.py FACTOR: make this clip's score louder or quieter (all instrument gains)
import re,sys
k=float(sys.argv[1]); f='mus_'+re.search(r"^SC='(\w+)'",open('lines.py',encoding='utf8').read(),re.M)[1]+'.py'; s=open(f,encoding='utf8').read()
s=re.sub(r"^((?:\w+=''')?[a-z]{2,3} )(\.\d+)",lambda m:m[1]+('%.3f'%(float(m[2])*k)).lstrip('0'),s,flags=re.M); open(f,'w',encoding='utf8').write(s)
