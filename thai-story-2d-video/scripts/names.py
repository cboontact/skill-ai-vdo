# -*- coding: utf-8 -*-
"""names.py   how the voice reads a name: the spelling sent, a plain phonetic spelling of the right reading (+), and likely misreadings (-).
Same sounds give almost the same recording (distance near 0). Edit T, or import test()."""
import asyncio,edge_tts,subprocess,numpy as np,imageio_ffmpeg,sys
FF=imageio_ffmpeg.get_ffmpeg_exe()
T=[('วิชาญติ','+วิชาน ติ','-วิชานิต'),('คะธอน','+คะทอน','-คัดทอน'),('มอร์แกน เลอ เฟย์','+มอแกน เลอ เฟ','-มอระแกน เลอ เฟ'),('วาเน','+วาเน'),('วาร์เน','+วาเน','-วาระเน'),('กริฟฟิน','+กริบฟิน','-กะริบฟิน'),('แอนเชียนท์ วัน','+แอนเชียน วัน','-แอนเชียนทะ วัน'),('มอร์โด','+มอโด','-มอระโด'),('คลีอา','+คลี อา','-คะลีอา'),('ชาเวซ','+ชาเวส','+ชาเวด','-ชาเว'),('อิลลูมินา ติ','+อินลูมินา ติ','-อินลูมินาด'),('ธานอส','+ทานอด','-ทานออส','-ทะนอด'),('ดอร์มัมมู','+ดอมัมมู','-ดอระมัมมู'),('อกาม็อตโต','+อะกาม็อดโต','-อกกาม็อดโต'),('อกาม็อต โต','+อะกาม็อด โต'),('อเวนเจอร์ส','+อะเวนเจอ','+อะเวนเจ้อ','+อะเวนเจอส'),('สะเตรนจ์','+สะเตรน','-สะเตน'),('ดาร์กโฮล','+ดากโฮล','+ดากโฮน'),('Altron','+อัลตรอน','+อันตรอน','+อัลทรอน'),('วันเดอร์แมน','+วันเด้อแมน','+วันเดอแมน'),('อเมริกา','+อะเมริกา'),('วานด้า','+วานด้า'),('มาร์เวลล์','+มาเวล','+มาเวน'),('คอหมิก','+คอหมิก','-คอมิก'),('กะลาสี','+กะลาสี'),('ด็อกเตอร์','+ด็อกเต้อ','+ด็อกเตอ'),('บิลลี่','+บินลี่'),('ทอมมี่','+ทอมมี่')]
async def one(w,s):
    async with s:
        for r in range(5):
            a=b''
            try:
                async for x in edge_tts.Communicate(f'เขาชื่อ{w} จริงไหม','th-TH-NiwatNeural').stream():
                    if x['type']=='audio': a+=x['data']
                if a: break
            except Exception: await asyncio.sleep(1+r)
    x=np.frombuffer(subprocess.run([FF,'-v','error','-i','-','-ac','1','-ar','16000','-f','f32le','-'],input=a,capture_output=True).stdout,np.float32); return w,feat(x)
B=None
def feat(x):
    global B
    n=400;h=160; F=np.lib.stride_tricks.sliding_window_view(x,n)[::h]*np.hanning(n); P=abs(np.fft.rfft(F,512))**2
    if B is None:
        m=np.linspace(0,2595*np.log10(1+8000/700),28); f=700*(10**(m/2595)-1); b=np.fft.rfftfreq(512,1/16000); B=np.array([np.clip(np.minimum((b-f[i])/(f[i+1]-f[i]),(f[i+2]-b)/(f[i+2]-f[i+1])),0,None) for i in range(26)])
    M=np.log10(P@B.T+1e-5); k=M.max(1)>M.max()-4; i=np.nonzero(k)[0]; return M[i[0]:i[-1]+1]
def dist(a,b):
    C=np.sqrt(((a[:,None]-b[None])**2).mean(2)); D=np.full((len(a)+1,len(b)+1),1e9); D[0,0]=0
    for i in range(len(a)):
        for j in range(max(0,i-40),min(len(b),i+41)): D[i+1,j+1]=C[i,j]+min(D[i,j],D[i,j+1]+.05,D[i+1,j]+.05)
    return D[-1,-1]/len(a)
async def go(T):
    s=asyncio.Semaphore(6); W=sorted({w.lstrip('+-') for t in T for w in t}); return dict(await asyncio.gather(*[one(w,s) for w in W]))
def test(T):
    E=asyncio.run(go(T))
    for t in T: print(t[0],'|',' '.join(f'{w} {dist(E[t[0]],E[w[1:]]):.2f}' for w in t[1:]),flush=True)
if __name__=='__main__': test(T)
