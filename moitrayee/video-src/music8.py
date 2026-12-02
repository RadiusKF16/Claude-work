# Music + sound for scene8 ("knock knock" thank-you note). Timings match scene8.html.
import numpy as np, wave
SR=44100; DUR=32.1; N=int(SR*DUR)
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

KNOCKS=[5.25,5.48,5.71]
T_SLIDE,T_REST,T_OPEN=6.2,7.6,9.1
P1,P1G=11.1,.72; P2,P2G=17.7,.85; P3,P3G=22.6,.9; P4,P4G=26.8,.62
S=3.1  # shift vs. the first cut

# --- wooden door knock
def knock(g=1.0):
    x=t(.35); n=lowpass(rng.standard_normal(len(x)),.08)
    body=np.sin(2*np.pi*95*x)*np.exp(-x*28)+.6*np.sin(2*np.pi*190*x)*np.exp(-x*40)+.3*np.sin(2*np.pi*410*x)*np.exp(-x*70)
    return (body+1.8*n*np.exp(-x*90))*np.minimum(1,x*2000)*.55*g
for k,tt in enumerate(KNOCKS): add(knock(1.15 if k==0 else .95),tt,pan=.1)
# soft room tone under the corridor
x=t(6.0); add(lowpass(rng.standard_normal(len(x)),.01)*np.sin(np.pi*x/6.0)*.25,0)
# intro while he walks up: soft low pad + slow, curious music-box steps, hushed just before the knocks
# --- envelope sliding across the floor
d=T_REST-T_SLIDE; x=t(d); n=rng.standard_normal(len(x))
sw=lowpass(n,.18)-lowpass(n,.02); env=np.sin(np.pi*np.minimum(1,x/d))**.7*np.exp(-x*.6)
add(sw*env*.28,T_SLIDE,pan=-.2)
# --- seal crack + paper rustle
x=t(.12); add(rng.standard_normal(len(x))*np.exp(-x*60)*.35,T_OPEN,pan=0)
x=t(1.0); n=rng.standard_normal(len(x)); add((n-lowpass(n,.05))*np.sin(np.pi*x/1.0)*.06,T_OPEN+.2,pan=.2)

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

# chords (A major): intro, then one or two per page
chord([57,61,64,68],45,6.4,11.1,.6)                       # Amaj7 (soft, as the envelope arrives)
chord([57,61,64],45,11.1,14.1); chord([54,57,61],42,14.1,17.4)   # A | F#m
chord([50,54,57,61],38,17.6,20.1); chord([52,56,59,62],40,20.1,22.5)  # Dmaj7 | E7
chord([54,57,61],42,22.5,24.5); chord([50,54,57],38,24.5,25.7); chord([52,56,59],40,25.7,26.8)  # F#m | D | E
# walking-up intro
add(pad([45,52,57],5.2,.7),0.2)
for k,m in enumerate([69,72,76,74,72,71]): add(mbox(m,2.0,.55),0.5+k*0.78,pan=-.3+.12*k)
# melody: one music-box note per line
mel1=[76,81,85,83,81,80,81]; mel2=[78,81,None,81,85]; mel3=[81,83,85]
for k,m in enumerate(mel1): add(mbox(m),P1+k*P1G,pan=rng.uniform(-.3,.3))
for k,m in enumerate(mel2):
    if m: add(mbox(m),P2+k*P2G,pan=rng.uniform(-.3,.3))
add(mbox(90,2.5,.5),P2+2*P2G,pan=.4)                     # little sparkle on the ornament
for k,m in enumerate(mel3): add(mbox(m),P3+k*P3G,pan=rng.uniform(-.3,.3))
# finale: "See you" then the big bright chord on "Saturday", ringing to the end
add(mbox(81),P4,pan=-.2)
FIN=P4+P4G
def stab(notes,d,g):
    x=t(d); s=np.zeros(len(x))
    for m in notes:
        for det in (-.004,0,.004):
            fr=f(m)*(1+det); s+=sum(np.sin(2*np.pi*fr*h*x)/h for h in range(1,9))
    return s*np.exp(-x*.45)*np.minimum(1,x*300)*g
x=t(1.2); add(lowpass(rng.standard_normal(len(x)),.3)*np.linspace(0,1,len(x))**2.5*0.05,FIN-1.2)   # riser
add(stab([45,57,61,64,69,73,76],DUR-FIN,.02),FIN)
add(pad([57,61,64,69,73],DUR-FIN,1.3),FIN-.1); add(bass(33,DUR-FIN,1.2),FIN)
crash=lambda d:(lambda n:n-lowpass(n,.2))(rng.standard_normal(int(d*SR)))*np.exp(-t(d)*1.4)
add(crash(3.0)*0.07,FIN,pan=-.2)
for i,m in enumerate([81,85,88,93,97]): add(mbox(m,2.4,.9),FIN+0.05+i*0.09,pan=-.4+.2*i)
for k,m in enumerate([88,85,81,85]): add(mbox(m,2.4,.7),P4+(2+k)*P4G+.1,pan=rng.uniform(-.4,.4))
# high note on "Kaustubh"
add(mbox(93,4,.8),P4+5*P4G,pan=.1); add(mbox(97,4,.6),P4+5*P4G+.06,pan=-.1)
for i in range(30):
    x=t(1.6); fr=rng.uniform(3000,7000)
    add(np.sin(2*np.pi*fr*x)*np.exp(-x*rng.uniform(3,7))*0.025,FIN+rng.uniform(0,4),pan=rng.uniform(-.8,.8))

# light reverb, fades, normalise
ir_t=t(1.4); ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*3.8); ir[0]=0
def conv(a):
    n=len(a)+len(ir); F=1<<(n-1).bit_length()
    return np.fft.irfft(np.fft.rfft(a,F)*np.fft.rfft(ir,F),F)[:len(a)]
L2=L+0.02*conv(L); R2=R+0.02*conv(R)
fade=np.ones(N); k=int(0.8*SR); fade[-k:]=np.linspace(1,0,k)**1.3
L2*=fade; R2*=fade
pk=max(np.abs(L2).max(),np.abs(R2).max()); L2/=pk/0.89; R2/=pk/0.89
st=(np.stack([L2,R2],1)*32767).astype('<i2')
w=wave.open('music8.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print('ok',DUR)
