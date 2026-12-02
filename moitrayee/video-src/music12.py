# Music + sound for scene8 ("knock knock" thank-you note). Timings match scene8.html.
import numpy as np, wave
SR=44100; DUR=17.3; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(11)
def f(n): return 440*2**((n-69)/12)
def t(d): return np.arange(int(d*SR))/SR
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR)
    if i>=N: return
    j=min(N,i+len(sig)); s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt((1-pan)/2)*1.41; R[i:j]+=s*np.sqrt((1+pan)/2)*1.41
def lowpass(a,k):  # simple one-pole
    out=np.empty_like(a); y=0.0
    for i,v in enumerate(a): y+=k*(v-y); out[i]=y
    return out

T_SLIDE,T_REST,T_OPEN=5.0,5.9,6.0
P1,P2,P3=7.15,11.05,14.05
# the reel's own knocks only (footsteps/echo between them gated out)
import wave as _w
KL=np.zeros(N); KR=np.zeros(N)
_r=_w.open('refsrc.wav'); _d=np.frombuffer(_r.readframes(_r.getnframes()),np.int16).reshape(-1,2).astype(float)/32768; _r.close()
for on in (0.225,0.825,1.405,2.095,2.28,2.45):
    i0=int(on*SR); n=int(0.20*SR); seg=_d[i0:i0+n].copy()
    env=np.ones(n); fi=int(.004*SR); env[:fi]=np.linspace(0,1,fi); fo=int(.09*SR); env[-fo:]=np.linspace(1,0,fo)**2
    seg*=env[:,None]; j=int((on-0.10)*SR); KL[j:j+n]+=seg[:,0]*1.6; KR[j:j+n]+=seg[:,1]*1.6
# the reminder slipping under the door
x=t(.5); n=rng.standard_normal(len(x)); add((lowpass(n,.25)-lowpass(n,.03))*np.sin(np.pi*x/.5)**.8*.22,3.42,pan=.1)
x=t(.6); n=rng.standard_normal(len(x)); add((lowpass(n,.2)-lowpass(n,.02))*np.sin(np.pi*x/.6)*.18,T_SLIDE,pan=-.2)
x=t(.1); add(rng.standard_normal(len(x))*np.exp(-x*60)*.3,T_OPEN)
# --- instruments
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
    env=np.minimum(1,x/0.8)*np.minimum(1,(d-x)/0.8)
    return s*env*0.026*g
def bass(m,d,g=1.0):
    x=t(d); return np.sin(2*np.pi*f(m)*x)*np.exp(-x*.9)*np.minimum(1,x*200)*0.28*g
def chord(notes,b,start,end,g=1.0):
    add(pad(notes,end-start+.6,g),start-.3); add(bass(b,end-start+.3,g),start)

def stab(notes,d,g):
    x=t(d); s=np.zeros(len(x))
    for m in notes:
        for det in (-.004,0,.004):
            fr=f(m)*(1+det); s+=sum(np.sin(2*np.pi*fr*h*x)/h for h in range(1,9))
    return s*np.exp(-x*.45)*np.minimum(1,x*300)*g
chord([57,61,64,68],45,2.55,7.15,.55)
for i,m in enumerate([76,81]): add(mbox(m,2.0,.55),2.65+i*.14,pan=-.2+.4*i)   # the card
for i,m in enumerate([81,85,88]): add(mbox(m,2.0,.6),3.75+i*.1,pan=-.3+.3*i)   # "Ready?" lands
for i,m in enumerate([76,81,85]): add(mbox(m,2.0,.9),T_OPEN+.05+i*.12,pan=-.3+.3*i)
chord([57,61,64],45,7.15,9.1); chord([54,57,61],42,9.1,11.05)
chord([50,54,57,61],38,11.05,12.55); chord([52,56,59,62],40,12.55,14.05)
for i,m in enumerate([81,85,83,81]): add(mbox(m),P1+i*.75,pan=rng.uniform(-.3,.3))
for i,m in enumerate([78,81,85]): add(mbox(m),P2+i*.7,pan=rng.uniform(-.3,.3))
FIN=P3
x=t(.8); add(lowpass(rng.standard_normal(len(x)),.3)*np.linspace(0,1,len(x))**2.5*0.05,FIN-.8)
add(stab([45,57,61,64,69,73,76],DUR-FIN,.02),FIN)
add(pad([57,61,64,69,73],DUR-FIN,1.3),FIN-.1); add(bass(33,DUR-FIN,1.2),FIN)
crash=lambda d:(lambda n:n-lowpass(n,.2))(rng.standard_normal(int(d*SR)))*np.exp(-t(d)*1.4)
add(crash(2.5)*0.07,FIN,pan=-.2)
for i,m in enumerate([81,85,88,93,97]): add(mbox(m,2.2,.9),FIN+0.05+i*0.08,pan=-.4+.2*i)
add(mbox(93,2.5,.7),FIN+1.4); add(mbox(97,2.5,.55),FIN+1.46)
# light reverb, fades, normalise
ir_t=t(1.4); ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*3.8); ir[0]=0
def conv(a):
    n=len(a)+len(ir); F=1<<(n-1).bit_length()
    return np.fft.irfft(np.fft.rfft(a,F)*np.fft.rfft(ir,F),F)[:len(a)]
L2=L+0.02*conv(L)+KL; R2=R+0.02*conv(R)+KR
fade=np.ones(N); k=int(0.8*SR); fade[-k:]=np.linspace(1,0,k)**1.3
L2*=fade; R2*=fade
pk=max(np.abs(L2).max(),np.abs(R2).max()); L2/=pk/0.89; R2/=pk/0.89
st=(np.stack([L2,R2],1)*32767).astype('<i2')
w=wave.open('music12.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print('ok',DUR)
