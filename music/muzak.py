# Elevator muzak generator: synthesises an 8-bar bossa loop from scratch
# (FM electric piano, vibraphone, bass, brushes, shaker) with numpy + scipy.
# Usage: python3 muzak.py out.wav
# Tempo is set so one bar = 2.8 s (BAR); change BAR to match your animation.
# The loop is seamless: the reverb tail wraps back onto the start.
import numpy as np, wave, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=44100; BAR=2.8; BEAT=BAR/4; NB=8; L=int(SR*BAR*NB); TAIL=int(SR*4)
rng=np.random.default_rng(7)
mix=np.zeros((L+TAIL,2))
def mf(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.0,gain=1.0):
    i=int(t*SR); n=min(len(sig),len(mix)-i)
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    mix[i:i+n,0]+=sig[:n]*l*gain; mix[i:i+n,1]+=sig[:n]*r*gain
def rhodes(m,dur,vel=1.0):
    f=mf(m); n=int(SR*(dur+1.2)); t=np.arange(n)/SR
    idx=1.8*np.exp(-t*6)*vel
    s=np.sin(2*np.pi*f*t+idx*np.sin(2*np.pi*f*t))+0.25*np.sin(2*np.pi*2*f*t)*np.exp(-t*3)
    env=np.minimum(1,t/0.004)*np.exp(-t*1.4)
    rel=np.clip(1-(t-dur)/0.35,0,1); s=s*env*rel*(1+0.12*np.sin(2*np.pi*4.5*t))
    return s*vel
def vibes(m,dur):
    f=mf(m); n=int(SR*(dur+1.5)); t=np.arange(n)/SR
    s=np.sin(2*np.pi*f*t)+0.18*np.sin(2*np.pi*4*f*t)*np.exp(-t*8)+0.06*np.sin(2*np.pi*10*f*t)*np.exp(-t*20)
    env=np.minimum(1,t/0.003)*np.exp(-t*1.1); rel=np.clip(1-(t-dur)/0.6,0,1)
    return s*env*rel*(1+0.35*np.sin(2*np.pi*5.5*t))
def bass(m,dur):
    f=mf(m); n=int(SR*(dur+0.3)); t=np.arange(n)/SR
    s=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)*np.exp(-t*5)
    env=np.minimum(1,t/0.006)*np.exp(-t*1.8); rel=np.clip(1-(t-dur)/0.08,0,1)
    return s*env*rel
def noise(n): return rng.standard_normal(n)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
def brush(dur=0.22,g=1.0):
    n=int(SR*dur); t=np.arange(n)/SR
    return bp(noise(n),1500,7000)*np.sin(np.pi*np.clip(t/dur,0,1))**1.5*g
def shaker():
    n=int(SR*0.07); t=np.arange(n)/SR
    return bp(noise(n),5000,12000)*np.exp(-t*60)
def kick():
    n=int(SR*0.35); t=np.arange(n)/SR
    return np.sin(2*np.pi*(55*t+40*(1-np.exp(-t*30))/30))*np.exp(-t*9)
def rim():
    n=int(SR*0.06); t=np.arange(n)/SR
    return (bp(noise(n),1800,4000)*0.6+np.sin(2*np.pi*1700*t))*np.exp(-t*80)

chords=[[52,55,59,62],[55,59,60,64],[53,57,60,64],[53,57,59,64],
        [55,59,62,66],[55,61,64,66],[53,57,60,64],[53,56,59,62]]
roots=[36,33,38,31,40,33,38,31]
mel=[[(0,76,1.5),(1.5,74,.5),(2,71,1),(3,67,1)],
     [(0,69,1.5),(1.5,72,.5),(2,76,2)],
     [(0,77,1.5),(1.5,76,.5),(2,74,1),(3,72,1)],
     [(0,71,3),(3,74,1)],
     [(0,79,1.5),(1.5,78,.5),(2,76,1),(3,74,1)],
     [(0,73,1.5),(1.5,76,.5),(2,79,2)],
     [(0,77,1),(1,76,1),(2,74,1),(3,69,1)],
     [(0,71,2),(2,74,1),(3,77,1)]]
for b in range(NB):
    t0=b*BAR
    for (pos,d,v) in [(0,1.0,.8),(1.5,.45,.6),(2.5,1.3,.7)]:
        for k,m in enumerate(chords[b]):
            add(rhodes(m,d*BEAT,v),t0+pos*BEAT+k*0.012,pan=-0.25,gain=0.11)
    r=roots[b]
    for (pos,m,d) in [(0,r,1.4),(1.5,r+7,.45),(2,r+7,1.4),(3.5,r,.45)]:
        add(bass(m,d*BEAT),t0+pos*BEAT,gain=0.34)
    for (pos,m,d) in mel[b]:
        add(vibes(m,d*BEAT),t0+pos*BEAT,pan=0.3,gain=0.13)
    for e in range(8):
        sw=0.55 if e%2 else 0.0   # light swing on off-beats
        add(shaker(),t0+(e+sw*0.3)*BEAT/2,pan=0.5,gain=0.035*(0.7 if e%2 else 1))
    for q in (1,3): add(brush(0.25),t0+q*BEAT-0.05,pan=-0.1,gain=0.05)
    add(kick(),t0,gain=0.25); add(kick(),t0+2*BEAT,gain=0.18)
    add(rim(),t0+1.5*BEAT,pan=0.1,gain=0.05); add(rim(),t0+3*BEAT,pan=0.1,gain=0.05)
# fold the tail back onto the start so it loops seamlessly
mix[:TAIL]+=mix[L:L+TAIL]; mix=mix[:L]
# small-room reverb (synthetic decaying noise IR), wrapped circularly for looping
n=int(SR*1.6); t=np.arange(n)/SR
ir=np.stack([noise(n),noise(n)],1)*np.exp(-t*3.2)[:,None]; ir/=np.abs(ir).sum(0)/6
wet=np.zeros_like(mix)
for c in range(2):
    w=fftconvolve(np.concatenate([mix[:,c],mix[:,c]]),ir[:,c])[:2*L]
    wet[:,c]=w[L:2*L]
out=mix*0.8+wet*0.35
out=sosfilt(butter(2,9000,fs=SR,output='sos'),out,axis=0)  # mellow, elevator-speaker vibe
out=np.tanh(out/np.abs(out).max()*1.2)*0.85
pcm=(out*32767).astype(np.int16)
with wave.open(sys.argv[1],'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('wrote',L/SR,'s')
