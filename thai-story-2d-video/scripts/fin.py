import sys,subprocess,imageio_ffmpeg,json,re,concurrent.futures as C
from PIL import Image
F=imageio_ffmpeg.get_ffmpeg_exe(); V=sys.argv[1]
S=json.load(open('project.json',encoding='utf-8'))['scenes']
T=[s['start']+(s['end']-s['start'])*q for s in S for q in(.35,.8)]
def shot(a): i,t=a; subprocess.run([F,'-v','error','-ss',f'{t:.2f}','-i',V,'-frames:v','1','-vf','scale=216:384','-y',f'test/z{i}.png'],check=True)
def chk(_):
    r=subprocess.run([F,'-hide_banner','-nostats','-i',V,'-vf','blackdetect=d=0.3','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr
    return [x.strip() for x in r.splitlines() if re.search(r'Duration|Stream #0|black_start|rror|^frame|^\s+(I|Peak):',x)][-14:]
with C.ThreadPoolExecutor(4) as e:
    k=e.submit(chk,0); list(e.map(shot,enumerate(T)))
    for j in range(2):
        o=Image.new('RGB',(8*220,2*388),'white')
        for i in range(min(16,len(T)-j*16)): o.paste(Image.open(f'test/z{j*16+i}.png'),((i//2)*220,(i%2)*388))
        o.save(f'test/fin{j}.png')
    print('\n'.join(k.result()))
