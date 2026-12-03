import numpy as np, wave
SR=44100; DUR=292/30; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(5)
def f(n): return 440*2**((n-69)/12)
def t(d): return np.arange(int(d*SR))/SR
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR)
    if i<0: sig=sig[-i:]; i=0
    if i>=N: return
    j=min(N,i+len(sig)); s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt((1-pan)/2)*1.41; R[i:j]+=s*np.sqrt((1+pan)/2)*1.41
def lowpass(a,k):
    out=np.empty_like(a); y=0.0
    for i,v in enumerate(a): y+=k*(v-y); out[i]=y
    return out
def mbox(m,d=2.2,g=1.0):
    x=t(d); fr=f(m)
    s=np.sin(2*np.pi*fr*x)+0.35*np.sin(2*np.pi*2*fr*x)*np.exp(-x*3)+0.12*np.sin(2*np.pi*4.2*fr*x)*np.exp(-x*8)
    return s*np.exp(-x*2.4)*np.minimum(1,x*400)*0.30*g
def pad(notes,d,g=1.0):
    x=t(d); s=np.zeros(len(x))
    for m in notes:
        for det in (-0.1,0.1):
            fr=f(m+det)
            for h,a in ((1,1),(2,.3),(3,.12),(4,.05)): s+=a*np.sin(2*np.pi*fr*h*x+rng.uniform(0,6))
    env=np.minimum(1,x/0.6)*np.minimum(1,(d-x)/0.6)
    return s*env*0.026*g
def bass(m,d,g=1.0):
    x=t(d); return np.sin(2*np.pi*f(m)*x)*np.exp(-x*.9)*np.minimum(1,x*200)*0.28*g
def chord(notes,b,start,end,g=1.0):
    add(pad(notes,end-start+.6,g),start-.3); add(bass(b,end-start+.3,g),start)
REV=4.55   # seal revealed
chord([57,61,64,68],45,0.2,2.3,.7); chord([54,57,61,64],42,2.3,REV,.75)
chord([50,54,57,61],38,REV,5.3,.9); chord([52,56,59,62],40,5.3,6.0,.9)
chord([57,61,64,69,73],33,6.0,DUR,1.2)
# music-box: unhurried, curious steps while the stamp presses
for k,m in enumerate([76,81,80,81,83,85,83,81,80,78,76]): add(mbox(m,2.0,.55),0.35+k*.36,pan=-.3+.06*k)
# reveal: soft glint + little rising run
x=t(1.6); add(np.sin(2*np.pi*f(100)*x)*np.exp(-x*5)*.05,REV,pan=.3)
for i,m in enumerate([81,85,88,93]): add(mbox(m,2.4,.8),REV+.02+i*.08,pan=-.3+.2*i)
# details lines
for tt,m in [(5.35,88),(6.05,85),(6.75,81),(7.25,93)]: add(mbox(m,2.6,.75),tt,pan=rng.uniform(-.3,.3))
for i in range(18):
    x=t(1.4); fr=rng.uniform(3000,7000)
    add(np.sin(2*np.pi*fr*x)*np.exp(-x*rng.uniform(3,7))*0.02,REV+rng.uniform(0,3.5),pan=rng.uniform(-.8,.8))
ir_t=t(1.4); ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*3.8); ir[0]=0
def conv(a):
    n=len(a)+len(ir); F=1<<(n-1).bit_length()
    return np.fft.irfft(np.fft.rfft(a,F)*np.fft.rfft(ir,F),F)[:len(a)]
L2=L+0.02*conv(L); R2=R+0.02*conv(R)
fade=np.ones(N); k=int(0.6*SR); fade[-k:]=np.linspace(1,0,k)**1.3; L2*=fade; R2*=fade
pk=max(np.abs(L2).max(),np.abs(R2).max()); L2/=pk/0.89; R2/=pk/0.89
st=(np.stack([L2,R2],1)*32767).astype('<i2')
w=wave.open('musicT.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
